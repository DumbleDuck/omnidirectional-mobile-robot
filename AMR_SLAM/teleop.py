import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64
from geometry_msgs.msg import TwistStamped
# import keyboard

class Movement(Node):
    def __init__(self):
        super().__init__('teleop')
        self.publisher_wheel1 = self.create_publisher(Float64, '/wheel1', 10)
        self.publisher_wheel2 = self.create_publisher(Float64, '/wheel2', 10)
        self.publisher_wheel3 = self.create_publisher(Float64, '/wheel3', 10)
        self.speed_scale = 10.0

        self.subscriber = self.create_subscription(TwistStamped,'/cmd_vel', self.cmd_vel_callback, 10)
        self.subscriber 

    def cmd_vel_callback(self, msg: TwistStamped):
        linear_x = msg.twist.linear.x
        angular_z = msg.twist.angular.z

        msg_wheel1 = Float64()
        msg_wheel2 = Float64()
        msg_wheel3 = Float64()

        msg_wheel1.data = self.speed_scale *(-linear_x+ angular_z)
        msg_wheel2.data = self.speed_scale *(angular_z)
        msg_wheel3.data = self.speed_scale *(linear_x+ angular_z)

        self.publisher_wheel1.publish(msg_wheel1)
        self.publisher_wheel2.publish(msg_wheel2)
        self.publisher_wheel3.publish(msg_wheel3)

    # def robo_move(self):
    #     msg_wheel1 = Float64()
    #     msg_wheel2 = Float64()
    #     msg_wheel1.data = 1.0  
    #     msg_wheel2.data = -1.0 
    #     self.publisher_wheel1.publish(msg_wheel1)
    #     self.publisher_wheel2.publish(msg_wheel2)

def main(args=None):
    rclpy.init(args=args)
    node = Movement()
    rclpy.spin(node)
    node.destroy_node()
    rclpy.shutdown()