import rclpy
from rclpy.node import Node
from geometry_msgs.msg import PoseStamped, Twist
import math

class PlannerNode(Node):
    def __init__(self):
        super().__init__('planner_node')

        # Suscriptor a la pose filtrada
        self.sub = self.create_subscription(
            PoseStamped,
            '/pose_filtered',
            self.callback,
            10
        )

        # Publicador de cmd_vel
        self.pub = self.create_publisher(Twist, '/cmd_vel', 10)

        # Distancia mínima para evitar obstáculos
        self.safe_distance = 0.5

    def callback(self, msg):
        # Calcular distancia desde (0,0)
        distance = math.sqrt(msg.pose.position.x**2 + msg.pose.position.y**2)

        twist = Twist()

        if distance < self.safe_distance:
            # Evadir obstáculo: parar y girar
            twist.linear.x = 0.0
            twist.angular.z = 0.5
        else:
            # Avanzar hacia adelante
            twist.linear.x = 0.5
            twist.angular.z = 0.0

        self.pub.publish(twist)
        self.get_logger().info(
            f"Cmd_vel publicado: linear.x={twist.linear.x}, angular.z={twist.angular.z}"
        )

def main(args=None):
    rclpy.init(args=args)
    node = PlannerNode()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()
