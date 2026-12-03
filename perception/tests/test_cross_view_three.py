"""Three-view synchronization shares identities and buffers; geometry stays pair-scoped."""
import json
from unittest.mock import Mock, patch
import numpy as np
import pytest
from plugins.cross_view_object_consistency import Synchronizer, CrossViewObjectConsistencyPlugin, NAME
from test_cross_view_object_consistency import record, scene
from plugins.cross_view_geometry import calibration


def rig():
    return dict(camera_ids=list('abc'), device_ids=[x*32 for x in 'abc'],
                topics={s:{r:f'/{s}/{r}' for r in ('rgb','objects')} for s in 'abc'})


def source(i, stamp=1_010_000_000, seq=1, session=None):
    c='abc'[i];session=session or f'{i+1:032x}'
    return dict(stamp_ns=stamp,frame_id=f'motus.capture/1|{c}|{c}_color_optical_frame|{session}|{seq}|host_read|{c*32}')


def sync(config=None):
    s=Synchronizer(config or rig());s.start_ns=1_000_000_000;return s


def feed(s,i,stamp=1_010_000_000,seq=1,session=None,depth=False,points=None):
    src=source(i,stamp,seq,session)
    payload=dict(objects=[],source_size=[640,480])
    grid=None
    if s.cameras is not None:
        payload['objects'],grid=scene(points or [(0,0,1)],s.cameras[i])
    s.ingest(i,'rgb',src,None,stamp/1e9)
    s.ingest(i,'objects',src,payload,stamp/1e9)
    if depth:s.ingest(i,'depth',src,grid,stamp/1e9)


def full(s,**kwargs):
    for i in range(3):feed(s,i,**kwargs)


def test_three_without_calibration_keeps_three_pair_diagnostics_and_no_identity_claim():
    s=sync();full(s);r=s.result(1.02)
    assert r['three_view_complete'] and r['source_time_valid']
    assert r['participating_views']==list('abc')
    assert len(r['pair_diagnostics'])==3 and r['matched_targets']==[]
    assert r['reason']=='missing_calibration' and r['capability_level']==0
    assert r['sync_status']=='unqualified'


def test_global_span_rejects_chain_of_individually_close_neighbors():
    s=sync()
    for i in range(3):feed(s,i,1_010_000_000+i*30_000_000)
    r=s.result(1.08)
    assert not r['three_view_complete'] and not r['source_time_valid']
    assert r['reason']=='cross_view_time_offset_exceeded'
    assert [p['source_time_valid'] for p in r['pair_diagnostics']]==[True,False,True]
    assert r['time_offset_ms']==60 and r['pair_diagnostics'][1]['time_offset_ms']==60


@pytest.mark.parametrize('missing',range(3))
def test_partial_views_are_not_three_view_pass(missing):
    s=sync()
    for i in range(3):
        if i!=missing:feed(s,i)
    r=s.result(1.02)
    assert not r['three_view_complete'] and len(r['partial_evidence_views'])==2 and r['participating_views']==[]
    assert not r['camera_status'][missing]['valid']


@pytest.mark.parametrize('side',range(3))
def test_reopen_revokes_all_pairs_rejects_old_session_and_recovers(side):
    s=sync();full(s)
    feed(s,side,1_020_000_000,1,'f'*32)
    assert not s.result(1.03)['three_view_complete']
    for i in range(3):
        if i!=side:feed(s,i,1_020_000_000,2)
    assert s.result(1.03)['three_view_complete']
    s.ingest(side,'objects',source(side,1_021_000_000,3),{},1.021)
    assert s.result(1.03)['three_view_complete']


@pytest.mark.parametrize('role',['rgb','objects'])
def test_wrong_device_or_malformed_source_revokes_prior_matches(role):
    s=sync();full(s)
    src=source(2,1_020_000_000,2);src['frame_id']=src['frame_id'][:-32]+'d'*32
    s.ingest(2,role,src,{},1.02)
    assert not s.result(1.03)['three_view_complete']


def test_no_rgb_vop_retimestamping_or_tag_mismatch():
    s=sync();full(s)
    s.ingest(2,'objects',source(2,1_010_000_001,2),{},1.02)
    # Different tag AND timestamp is merely a new unmatched observation.
    assert s.result(1.02)['three_view_complete']
    s.ingest(2,'objects',source(2,1_010_000_000,3),{},1.02)
    assert not s.result(1.02)['three_view_complete']


def test_duplicates_do_not_refresh_timeout_and_recovery_needs_new_all_view_frames():
    s=sync();full(s)
    for i in range(3):s.ingest(i,'rgb',source(i),None,1.9)
    assert not s.result(2.1)['three_view_complete']
    full(s,stamp=2_200_000_000,seq=2)
    assert s.result(2.21)['three_view_complete']


@pytest.mark.parametrize('change',[{'device_ids':['a'*32]*3},{'camera_ids':['a','a','c']},
                                  {'device_ids':['a'*32,'b'*32]}, {'optical_frame_ids':['same']*3}])
def test_invalid_rigs(change):
    c=rig();c.update(change)
    with pytest.raises(ValueError):sync(c)


def test_reused_session_across_nonadjacent_cameras_rejected():
    s=sync();feed(s,0);feed(s,1);feed(s,2,session=f'{1:032x}')
    assert not s.result(1.02)['three_view_complete']


def test_actual_optical_label_can_differ_from_camera_id():
    c=rig();c['optical_frame_ids']=['camera_f_color_optical_frame','camera_l_color_optical_frame','camera_r_color_optical_frame']
    s=sync(c)
    for i in range(3):
        src=source(i);src['frame_id']=src['frame_id'].replace(f'{"abc"[i]}_color_optical_frame',c['optical_frame_ids'][i])
        s.ingest(i,'rgb',src,None,1.01);s.ingest(i,'objects',src,dict(objects=[]),1.01)
    assert s.result(1.02)['three_view_complete']


def calibrated(depth=False):
    c=rig();c.update(time_error_ms=1,static_pose_id='fixture',observed_pose_id='fixture')
    c['calibration']={x:dict(record(x,i*.15,420),device_id=x*32,calibration_version='v1',depth_registered=depth) for i,x in enumerate('abc')}
    return c


def test_geometry_is_pair_scoped_even_when_all_pairs_match():
    s=sync(calibrated(True));full(s,depth=True);r=s.result(1.02)
    assert all(p['state']=='consistent' and p['capability_level']==2 for p in r['pair_diagnostics'])
    assert r['state']!='consistent' and r['matched_targets']==[]


def test_unverified_pose_and_depth_degrade_without_fake_geometry():
    c=calibrated();c.pop('observed_pose_id');s=sync(c);full(s)
    assert all(p['reason']=='static_pose_unverified' for p in s.result(1.02)['pair_diagnostics'])
    s=sync(calibrated());full(s)
    assert all(p['capability_level']==1 for p in s.result(1.02)['pair_diagnostics'])


def test_pair_ambiguity_and_partial_occlusion_never_claim_triplet():
    s=sync(calibrated(True))
    feed(s,0,depth=True,points=[(0,0,1),(.025,0,1)])
    feed(s,1,depth=True,points=[(0,0,1),(.025,0,1)])
    feed(s,2,depth=True,points=[(.4,0,1)])
    r=s.result(1.02)
    assert any(p['state']=='ambiguous' for p in r['pair_diagnostics'])
    assert r['matched_targets']==[] and r['state']!='consistent'


def test_nine_ports_declared_configured_and_opened_with_exact_topics():
    c=rig()
    for side in 'abc':c['topics'][side]['depth']=f'/{side}/depth'
    p=CrossViewObjectConsistencyPlugin({'rig_json':json.dumps(c)},Mock())
    ports=p.get_tools()[0]['topic_in']
    assert len(ports)==9 and len({x['name'] for x in ports})==9
    assert {x['topic'] for x in ports}=={v for row in c['topics'].values() for v in row.values()}
    assert len(p.dispatch(NAME,{'action':'config'})['topic_in'])==9
    # Existing ROS test fakes verify subscription creation on the real plugin path.
    import sys,types
    modules={x:types.ModuleType(x) for x in ['rclpy','rclpy.node','rclpy.qos','sensor_msgs','sensor_msgs.msg','std_msgs','std_msgs.msg']}
    node=Mock();modules['rclpy.node'].Node=Mock(return_value=node)
    modules['rclpy.qos'].qos_profile_sensor_data=object()
    modules['sensor_msgs.msg'].CompressedImage=type('Image',(),{})
    modules['std_msgs.msg'].String=type('String',(),{})
    with patch.dict(sys.modules,modules):
        p._open({'input_topics':[x['topic'] for x in ports]})
    assert node.create_subscription.call_count==9
    assert len(p.dispatch(NAME,{'action':'info'})['topic_in'])==9
    assert len(CrossViewObjectConsistencyPlugin({},Mock()).get_tools()[0]['topic_in'])==6

def test_three_preflight_uses_global_span_and_observed_optical_bindings():
    from tools.capture_preflight import Audit
    topics={s+'_'+r:f'/{s}/{r}' for s in 'abc' for r in ('rgb','objects')}
    audit=Audit(topics,1000)
    for i,s in enumerate('abc'):
        for role in ('rgb','objects'):
            audit.observe(s+'_'+role,source(i,1_010_000_000+i*30_000_000),1_080_000_000)
    assert not audit.report(1_080_000_000,40)['ready']
    for i,s in enumerate('abc'):
        for role in ('rgb','objects'):
            audit.observe(s+'_'+role,source(i,1_100_000_000,2),1_100_000_000)
    r=audit.report(1_100_000_000,40)
    assert r['ready'] and len(r['rig_candidate']['camera_ids'])==3
    assert len(r['rig_candidate']['optical_frame_ids'])==3
