import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped
from collections import deque

class FilterNode(Node):
    def __init__(self):
        super().__init__('filter_node')

        # Suscriptor a /pose
        self.sub = self.create_subscription(
            PoseStamped,
            '/pose',
            self.callback,
            10
        )

    
        self.pub = self.create_publisher(PoseStamped, '/pose_filtered', 10)

        self.window_size = 5
        self.x_buffer = deque(maxlen=self.window_size)
        self.y_buffer = deque(maxlen=self.window_size)

    def callback(self, msg):
        self.x_buffer.append(msg.pose.position.x)
        self.y_buffer.append(msg.pose.position.y)

        filtered_msg = PoseStamped()
        filtered_msg.header.stamp = msg.header.stamp
        filtered_msg.pose.position.x = sum(self.x_buffer) / len(self.x_buffer)
        filtered_msg.pose.position.y = sum(self.y_buffer) / len(self.y_buffer)

        self.pub.publish(filtered_msg)
        self.get_logger().info(
            f"Pose filtrada: x={filtered_msg.pose.position.x:.2f}, y={filtered_msg.pose.position.y:.2f}"
        )

def main(args=None):
    rclpy.init(args=args)
    node = FilterNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
