import rclpy
from rclpy.node import Node
from sensor_msgs.msg import Image
from nav_msgs.msg import Odometry
from tf2_msgs.msg import TFMessage
from geometry_msgs.msg import TwistStamped


class Data(Node):
    def __init__(self):
        super().__init__('collect_data')  #The actual node name
        self.create_subscription(Image,'/camera', self.image_callback, 10)
        self.create_subscription(Odometry,'/odom', self.odom_callback, 10)
        self.create_subscription(TFMessage,'/tf', self.tf_callback, 10)
        self.create_subscription(TFMessage,'/tf_static', self.tf_static_callback, 10)
        self.create_subscription(TwistStamped,'/cmd_vel', self.input_callback, 10)

        # Storage for collected data
        self.data = {
            'image': None,
            'odom': None,
            'tf': None,
            'tf_static': None,
            'cmd_vel': None
        }

    # Callback functions
    def image_callback(self, msg: Image):
        self.data['image'] = msg
        self.get_logger().info("Image received")

    def odom_callback(self, msg: Odometry):
        self.data['odom'] = msg
        self.get_logger().info("Odometry received")

    def tf_callback(self, msg: TFMessage):
        self.data['tf'] = msg
        self.get_logger().info("TF received")

    def tf_static_callback(self, msg: TFMessage):
        self.data['tf_static'] = msg
        self.get_logger().info("Static TF received")

    def input_callback(self, msg: TwistStamped):
        self.data['cmd_vel'] = msg
        self.get_logger().info("Cmd_vel received")


def main(args=None):
    rclpy.init(args=args)
    node = Data()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()