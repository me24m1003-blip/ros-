import rclpy

from rclpy.node import Node
from example_interfaces.msg import Velocity

class VelocityPublisher(Node):
    def __init__(self):
        super().__init__('velocity_publisher')
        self.publisher_ = self.create_publisher(Velocity, 'velocity', 10)
        timer_period = 5.0  # seconds
        self.timer = self.create_timer(timer_period, self.timer_callback)
        self.drive_forwards = True
    def timer_callback(self):
        if self.drive_forwards:
            # drive forwards
            self.get_logger().info('Driving forwards')
            self.publisher_.publish(Velocity(left=5.0, right=-5.0))
        else:
            # turn on the spot
            self.get_logger().info('Turning')
            self.publisher_.publish(Velocity(left=2.5, right=2.5))
        # toggle mode
        self.drive_forwards = not self.drive_forwards
      opencv
      cv_bridge
      sensor_msgs
      geometry_msgs
import cv2
import cv2.aruco as aruco
import rclpy
from rclpy.node import Node
from cv_bridge import CvBridge
from sensor_msgs.msg import Image
from geometry_msgs.msg import PoseStamped

class ArucoDetector(Node):
    def __init__(self):
        super().__init__("aruco_detector")

        self.bridge = CvBridge()
        self.subscription = self.create_subscription(
            Image, "/camera/image_raw", self.image_callback, 10)

        self.pose_pub = self.create_publisher(PoseStamped, "/aruco_marker_pose", 10)

        self.parameters = aruco.Dictionary_get(aruco.DICT_4X4_50)

    def image_callback(self, msg):
        frame = self.bridge.imgmsg_to_cv2(msg, "bgr8")
        gray = cv2.cvtColor(frame, cv2.COLOR_BGR2GRAY)

        corners, ids, _ = aruco.detectMarkers(gray, self.parameters)

        if ids is not None:
            rvec, tvec, _ = aruco.estimatePoseSingleMarkers(corners, 0.05,
                                                            camera_matrix, dist_coeffs)
            pose = PoseStamped()
            pose.pose.position.x = float(tvec[0][0][0])
            pose.pose.position.y = float(tvec[0][0][1])
            pose.pose.position.z = float(tvec[0][0][2])

            self.pose_pub.publish(pose)
            distance = pose.z
            lateral_error = pose.x
            angular_error = atan2(pose.x, pose.z)
          from geometry_msgs.msg import Twist
from geometry_msgs.msg import PoseStamped

class DockingController(Node):
    def __init__(self):
        super().__init__("docking_controller")

        self.subscription = self.create_subscription(
            PoseStamped, "/aruco_marker_pose", self.pose_callback, 10)

        self.vel_pub = self.create_publisher(Twist, "/cmd_vel", 10)

    def pose_callback(self, pose):
        cmd = Twist()

        distance = pose.pose.position.z
        lateral = pose.pose.position.x
 if distance > 0.10:
   cmd.linear.x = 0.2 * (distance - 0.1)
cmd.angular.z = -1.5* lateral
else:
cmd.linear.x = 0.0
cmd.angular.z = 0.0
        self.vel_pub.publish(cmd)

def main():
    rclpy.init()
    rclpy.spin(ArucoDetector())
    rclpy.shutdown()
      
rclpy.init()
velocity_publisher = VelocityPublisher()
rclpy.spin(velocity_publisher)
velocity_publisher.destroy_node()
rclpy.shutdown()
