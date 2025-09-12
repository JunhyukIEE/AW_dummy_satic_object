#!/usr/bin/env python3
import rclpy
from rclpy.node import Node
from std_msgs.msg import Header
from geometry_msgs.msg import Quaternion
from tier4_simulation_msgs.msg import DummyObject

class TwoCarSpawner(Node):
    def __init__(self):
        super().__init__('two_car_spawner')
        self.pub = self.create_publisher(
            DummyObject, '/simulation/dummy_perception_publisher/object_info', 10
        )
        self._once_timer = self.create_timer(0.0, self._spawn_once)

    def _spawn_once(self):
        # Car1
        car1 = DummyObject()
        car1.header = Header(frame_id='map', stamp=self.get_clock().now().to_msg())
        car1.classification.label = 1   # CAR
        car1.classification.probability = 1.0
        car1.shape.type = 0  # BOUNDING_BOX
        car1.shape.dimensions.x = 1.0
        car1.shape.dimensions.y = 0.5
        car1.shape.dimensions.z = 3.0
        car1.initial_state.pose_covariance.pose.position.x = 2580.04
        car1.initial_state.pose_covariance.pose.position.y = 23630.4
        car1.initial_state.pose_covariance.pose.position.z = 0.0
        car1.initial_state.pose_covariance.pose.orientation = Quaternion(
            x=0.0, y=0.0, z=-0.965558, w=0.260187
        )
        car1.initial_state.pose_covariance.covariance = [0.0] * 36
        car1.action = 0
        self.pub.publish(car1)
        self.get_logger().info('Spawned Car1 at (2582.29, 23631.7)')

        # Car2
        car2 = DummyObject()
        car2.header = Header(frame_id='map', stamp=self.get_clock().now().to_msg())
        car2.classification.label = 1
        car2.classification.probability = 1.0
        car2.shape.type = 0
        car2.shape.dimensions.x = 1.0
        car2.shape.dimensions.y = 0.7
        car2.shape.dimensions.z = 3.0
        car2.initial_state.pose_covariance.pose.position.x = 2574.15
        car2.initial_state.pose_covariance.pose.position.y = 23629.7
        car2.initial_state.pose_covariance.pose.position.z = 0.0
        car2.initial_state.pose_covariance.pose.orientation = Quaternion(
            x=0.0, y=0.0, z=-0.966711, w=0.255872
        )
        car2.initial_state.pose_covariance.covariance = [0.0] * 36
        car2.action = 0
        self.pub.publish(car2)
        self.get_logger().info('Spawned Car2 at (2576.06, 23630.4)')

        self._once_timer.cancel()
        self.create_timer(0.1, self._quit)

    def _quit(self):
        rclpy.shutdown()

def main():
    rclpy.init()
    node = TwoCarSpawner()
    rclpy.spin_once(node, timeout_sec=0.05)

if __name__ == '__main__':
    main()
