import math
import time
import rclpy
from rclpy.node import Node
from geometry_msgs.msg import Twist
from turtlesim.msg import Pose
from std_srvs.srv import Empty

class YildizCizici(Node):
    def __init__(self):
        super().__init__('yildiz_cizici')
        self.declare_parameter('kenar', 4.0)
        self.kenar = self.get_parameter('kenar').get_parameter_value().double_value
        
        self.cmd_pub = self.create_publisher(Twist, '/turtle1/cmd_vel', 10)
        self.pose_sub = self.create_subscription(Pose, '/turtle1/pose', self.pose_callback, 10)
        self.clear_client = self.create_client(Empty, '/clear')
        
        self.pose = None
        self.get_logger().info(f'Yildiz cizici baslatildi. Kenar uzunlugu: {self.kenar}')

    def pose_callback(self, msg):
        self.pose = msg

    def aci_farki(self, hedef_aci, mevcut_aci):
        fark = hedef_aci - mevcut_aci
        while fark > math.pi:
            fark -= 2.0 * math.pi
        while fark < -math.pi:
            fark += 2.0 * math.pi
        return fark

    def dur(self):
        msg = Twist()
        self.cmd_pub.publish(msg)

    def ekrani_temizle(self):
        while not self.clear_client.wait_for_service(timeout_sec=1.0):
            self.get_logger().info('/clear servisi bekleniyor...')
        req = Empty.Request()
        future = self.clear_client.call_async(req)
        rclpy.spin_until_future_complete(self, future)
        self.get_logger().info('/clear servisi ile ekran temizlendi.')

    def go_to_goal(self, hedef_x, hedef_y, hedef_theta=0.0):
        while self.pose is None and rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.05)

        self.get_logger().info(f'Hedefe gidiliyor: ({hedef_x}, {hedef_y})')
        msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            dx = hedef_x - self.pose.x
            dy = hedef_y - self.pose.y
            mesafe = math.hypot(dx, dy)

            if mesafe < 0.03:
                break

            hedef_yon = math.atan2(dy, dx)
            hata_aci = self.aci_farki(hedef_yon, self.pose.theta)

            if abs(hata_aci) > 0.1:
                msg.linear.x = 0.0
                msg.angular.z = 2.5 * hata_aci
            else:
                msg.linear.x = min(2.5 * mesafe, 2.5)
                msg.angular.z = 2.0 * hata_aci

            self.cmd_pub.publish(msg)

        self.dur()
        time.sleep(0.2)

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.02)
            hata_aci = self.aci_farki(hedef_theta, self.pose.theta)

            if abs(hata_aci) < 0.005:
                break

            msg.linear.x = 0.0
            msg.angular.z = max(min(3.0 * hata_aci, 2.0), -2.0)
            if abs(msg.angular.z) < 0.15:
                msg.angular.z = 0.15 if hata_aci > 0 else -0.15

            self.cmd_pub.publish(msg)

        self.dur()
        self.get_logger().info(f'Konumlandi: ({self.pose.x:.2f}, {self.pose.y:.2f}), Aci: 0 derece')

    def duz_git(self, mesafe):
        rclpy.spin_once(self, timeout_sec=0.02)
        baslangic_x = self.pose.x
        baslangic_y = self.pose.y
        msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.01)
            gidilen = math.hypot(self.pose.x - baslangic_x, self.pose.y - baslangic_y)
            kalan = mesafe - gidilen

            if kalan <= 0.01:
                break

            msg.linear.x = max(min(2.5 * kalan, 2.0), 0.2)
            msg.angular.z = 0.0
            self.cmd_pub.publish(msg)

        self.dur()
        time.sleep(0.1)

    def sola_don(self, derece):
        rclpy.spin_once(self, timeout_sec=0.02)
        radyan = math.radians(derece)
        hedef_aci = self.aci_farki(self.pose.theta + radyan, 0.0)
        msg = Twist()

        while rclpy.ok():
            rclpy.spin_once(self, timeout_sec=0.01)
            kalan_aci = self.aci_farki(hedef_aci, self.pose.theta)

            if abs(kalan_aci) <= 0.004:
                break

            msg.linear.x = 0.0
            hiz = 2.5 * kalan_aci
            if abs(hiz) < 0.12:
                hiz = 0.12 if kalan_aci > 0 else -0.12
            msg.angular.z = max(min(hiz, 2.0), -2.0)
            self.cmd_pub.publish(msg)

        self.dur()
        time.sleep(0.1)

    def yildiz_ciz(self):
        self.go_to_goal(3.0, 3.0, 0.0)
        self.ekrani_temizle()
        time.sleep(0.3)

        self.get_logger().info('5 koseli yildiz ciziliyor...')
        for i in range(5):
            self.get_logger().info(f'Kenar {i+1}/5 ciziliyor...')
            self.duz_git(self.kenar)
            self.sola_don(144.0)

        self.get_logger().info('Yildiz cizimi tamamlandi.')

def main(args=None):
    rclpy.init(args=args)
    node = YildizCizici()
    try:
        node.yildiz_ciz()
    except KeyboardInterrupt:
        pass
    finally:
        node.dur()
        node.destroy_node()
        rclpy.shutdown()

if __name__ == '__main__':
    main()
