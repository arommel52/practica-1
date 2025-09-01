import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist, PoseStamped
import csv
from datetime import datetime

class LoggerNode(Node):
    def __init__(self):
        super().__init__('logger_node')

        # Suscriptores
        self.sub_cmd = self.create_subscription(Twist, '/cmd_vel', self.cmd_callback, 10)
        self.sub_pose = self.create_subscription(PoseStamped, '/pose', self.pose_callback, 10)

        # Archivo CSV
        self.csv_file = open('robot_log.csv', 'w', newline='')
        self.writer = csv.writer(self.csv_file)
        self.writer.writerow(['timestamp', 'pose_x', 'pose_y', 'linear_x', 'angular_z'])

        # Último comando
        self.last_cmd = None

    def cmd_callback(self, msg: Twist):
        # Guardar el último comando
        self.last_cmd = msg

    def pose_callback(self, msg: PoseStamped):
        if self.last_cmd is None:
            return  # esperar a recibir un cmd_vel

        timestamp = datetime.now().isoformat()
        self.writer.writerow([
            timestamp,
            msg.pose.position.x,
            msg.pose.position.y,
            self.last_cmd.linear.x,
            self.last_cmd.angular.z
        ])
        self.csv_file.flush()
        self.get_logger().info(
            f"Registro CSV: x={msg.pose.position.x:.2f}, y={msg.pose.position.y:.2f}, "
            f"lin={self.last_cmd.linear.x}, ang={self.last_cmd.angular.z}"
        )

def main(args=None):
    rclpy.init(args=args)
    node = LoggerNode()
    rclpy.spin(node)
    node.csv_file.close()
    node.destroy_node()
    rclpy.shutdown()
