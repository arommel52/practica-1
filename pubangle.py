import rclpy
from rclpy.node import Node
from std_msgs.msg import Int32

class NumberPublisher(Node):
    def __init__(self):
        super().__init__('number_publisher')
        self.publisher_ = self.create_publisher(Int32, 'anglealecito', 10)
        self.timer = self.create_timer(1.0, self.timer_callback)

    def timer_callback(self):
        try:
            X = int(input("Envía el número: "))
        except ValueError:
            self.get_logger().error("Por favor, ingresa un número entero válido.")
            return
        
        msg = Int32()
        msg.data = X
        self.publisher_.publish(msg)
        self.get_logger().info(f'Publicando: {msg.data}')

def main(args=None):
    rclpy.init(args=args)
    node = NumberPublisher()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()

if __name__ == '__main__':
    main()
