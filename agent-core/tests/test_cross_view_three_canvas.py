"""Exercise real Core canvas resolution with all nine cross-view inputs."""
from test_start_project_resolution import driver, _card, _conn, _start, _errors, GREEDY


def test_nine_repeated_formats_are_preserved_by_core_start(driver):
    topics=[f'/tri/{s}/{r}' for s in 'abc' for r in ('rgb','objects','depth')]
    formats=['image/jpeg','data/json','image/depth-zlib']*3
    cards=[_card(GREEDY,'cross_view_object_consistency')]
    connections=[]
    for i,(topic,fmt) in enumerate(zip(topics,formats)):
        src=f'tri-source-{i}'
        cards.append(_card(src,'test_sensor',[{'topic':topic,'format':fmt}]))
        conn=_conn(src,GREEDY,topic);conn.update(toPortIdx=str(i),format=fmt)
        connections.append(conn)
    assert _start({'cards':cards,'connections':connections}) is True
    assert driver.starts[GREEDY]['input_topics']==topics
    assert not _errors(driver.events)

import pytest


@pytest.mark.parametrize('with_depth',[False,True])
def test_three_view_multioutput_camera_card_and_three_vops_resolve_by_port_index(driver,with_depth):
    rgb=[{'topic':f'/three_view/{s}_live','format':'image/jpeg'} for s in 'abc']
    cards=[_card(GREEDY,'cross_view_object_consistency'),_card('three-rgb','piper_three_view',rgb)]
    connections=[];expected=[]
    for i,s in enumerate('abc'):
        conn=_conn('three-rgb',GREEDY,rgb[i]['topic']);conn.update(fromPortIdx=str(i),toPortIdx=str(i*3))
        connections.append(conn);expected.append(rgb[i]['topic'])
        obj=f'/vop/{s}/objects';cards.append(_card('vop-'+s,'vop',[{'topic':obj,'format':'data/json'}]))
        conn=_conn('vop-'+s,GREEDY,obj);conn['toPortIdx']=str(i*3+1)
        connections.append(conn);expected.append(obj)
        if with_depth:
            depth=f'/depth/{s}';cards.append(_card('depth-'+s,'test_depth',[{'topic':depth,'format':'image/depth-zlib'}]))
            conn=_conn('depth-'+s,GREEDY,depth);conn['toPortIdx']=str(i*3+2)
            connections.append(conn);expected.append(depth)
    assert _start({'cards':cards,'connections':connections})
    assert driver.starts[GREEDY]['input_topics']==expected
    assert not _errors(driver.events)
