"""Independent-process DDS diagnostic; never constitutes camera acceptance.

Run with sourced ROS environment, first `sub`, then `pub` in another process.
Exit 1 means no message received in the bounded discovery window.
"""
import json
import sys
import time

import rclpy
from rclpy.node import Node
from std_msgs.msg import String


def main():
    role = sys.argv[1]
    if role not in ("pub", "sub"):
        raise ValueError("Expected pub or sub")
    rclpy.init()
    node = Node("cross_view_process_probe_" + role)
    received = []
    topic = "/cross_view_offline_probe/state"
    endpoint = (node.create_publisher(String, topic, 10) if role == "pub" else
                node.create_subscription(String, topic, lambda m: received.append(m.data), 10))
    deadline = time.monotonic() + 12
    count = 0
    try:
        while time.monotonic() < deadline:
            if role == "pub":
                message = String()
                message.data = json.dumps({"diagnostic_only": True, "sequence": count})
                endpoint.publish(message)
                count += 1
            rclpy.spin_once(node, timeout_sec=.1)
            if received:
                break
        publishers = node.count_publishers(topic)
        print(json.dumps(dict(role=role, publishers=publishers, received=len(received))))
    finally:
        node.destroy_node()
        rclpy.shutdown()
    return int(role == "sub" and not received)


if __name__ == "__main__":
    sys.exit(main())
