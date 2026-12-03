"""Synthetic DDS software probe: run processor, subscriber, publisher independently.

Use a dedicated ROS_DOMAIN_ID and PYTHONPATH=perception. Never camera/VOP acceptance.
"""
import json
import sys
import time
import rclpy
from rclpy.executors import SingleThreadedExecutor
from rclpy.qos import qos_profile_sensor_data
from sensor_msgs.msg import CompressedImage
from std_msgs.msg import String
from plugins.cross_view_object_consistency import CrossViewObjectConsistencyPlugin, NAME


def main(role):
    if role not in ('processor','publisher','subscriber'):
        raise ValueError('processor, publisher or subscriber required')
    rclpy.init()
    executor=SingleThreadedExecutor()
    topics={s:{r:f'/pr426_software/{s}/{r}' for r in ('rgb','objects')} for s in 'abc'}
    output='/pr426_software/result'
    plugin=None
    node=rclpy.create_node('pr426_software_'+role)
    executor.add_node(node)
    observed=[]
    if role=='processor':
        plugin=CrossViewObjectConsistencyPlugin(dict(rig_json=json.dumps(dict(
            camera_ids=list('abc'),device_ids=[s*32 for s in 'abc'],topics=topics)),topic=output),executor)
        answer=plugin.dispatch(NAME,dict(action='start',input_topics=[v for row in topics.values() for v in row.values()]))
        if answer.get('state')!='running':raise RuntimeError(answer)
    elif role=='subscriber':
        def receive(msg):
            value=json.loads(msg.data)
            if value.get('three_view_complete') and value.get('source_time_valid'):observed.append(value)
        node.create_subscription(String,output,receive,10)
    else:
        publishers={(s,r):node.create_publisher(CompressedImage if r=='rgb' else String,t,qos_profile_sensor_data)
                    for s,row in topics.items() for r,t in row.items()}
    end=time.monotonic()+12;seq=0;next_frame=0
    try:
        while time.monotonic()<end:
            if role=='publisher' and time.monotonic()>=next_frame:
                seq+=1;stamp=time.time_ns();next_frame=time.monotonic()+.1
                for i,s in enumerate('abc'):
                    tag=f'motus.capture/1|{s}|{s}_color_optical_frame|{i+1:032x}|{seq}|host_read|{s*32}'
                    rgb=CompressedImage();rgb.header.frame_id=tag
                    rgb.header.stamp.sec,rgb.header.stamp.nanosec=divmod(stamp,10**9)
                    rgb.format='jpeg';rgb.data=b'\xff\xd8\xff\xd9'  # Envelope only, no real image.
                    obj=String();obj.data=json.dumps(dict(source=dict(frame_id=tag,stamp_ns=stamp),objects=[],source_size=[640,480]))
                    publishers[s,'rgb'].publish(rgb);publishers[s,'objects'].publish(obj)
            executor.spin_once(timeout_sec=.03)
            if observed:break
        print(json.dumps(dict(role=role,synthetic_only=True,received=len(observed),
              three_view_complete=bool(observed),participating_views=observed[0]['participating_views'] if observed else [])))
        return int(role=='subscriber' and not observed)
    finally:
        if plugin:plugin.stop()
        executor.remove_node(node);node.destroy_node();executor.shutdown();rclpy.shutdown()


if __name__=='__main__':
    sys.exit(main(sys.argv[1]))
