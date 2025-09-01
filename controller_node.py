import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
import math

class ControllerNode(Node):
    def __init__(self):
        super().__init__('controller_node')

        # Suscriptor a comandos de velocidad
        self.sub = self.create_subscription(
            Twist,
            '/cmd_vel',
            self.callback,
            10
        )

        # Publicador de pose simulada
        self.pub = self.create_publisher(PoseStamped, '/pose', 10)

        # Estado interno del robot
        self.x = 0.0
        self.y = 0.0
        self.theta = 0.0

        # Intervalo de simulación
        self.dt = 0.2

    def callback(self, msg: Twist):
        # Simulación simple: actualización de pose
        self.x += msg.linear.x * math.cos(self.theta) * self.dt
        self.y += msg.linear.x * math.sin(self.theta) * self.dt
        self.theta += msg.angular.z * self.dt

        # Publicar pose simulada
        pose_msg = PoseStamped()
        pose_msg.header.stamp = self.get_clock().now().to_msg()
        pose_msg.pose.position.x = self.x
        pose_msg.pose.position.y = self.y

        self.pub.publish(pose_msg)
        self.get_logger().info(
            f"Pose simulada: x={self.x:.2f}, y={self.y:.2f}, theta={self.theta:.2f}"
        )

def main(args=None):
    rclpy.init(args=args)
    node = ControllerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
