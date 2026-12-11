import rclpy
from rclpy.node import Node
from std_msgs.msg import Float64, String

from otonom_arac.fonksiyonlar import hiz_kontrol, engel_karar, son_karar

HIZ_LIMITI = 50.0  # km/sa


class KararNode(Node):
    def __init__(self):
        super().__init__('karar_node')
        # Gelen son değerler (henüz mesaj gelmediyse None)
        self.hiz = None
        self.mesafe = None

        # Son mesajların geldiği zaman
        self.hiz_zamani = None
        self.mesafe_zamani = None

        # İki topic'i dinle
        self.create_subscription(Float64, 'arac_hizi', self.hiz_callback, 10)
        self.create_subscription(Float64, 'engel_mesafesi', self.mesafe_callback, 10)

        # Sonucu /karar'a yayınla
        self.karar_pub = self.create_publisher(String, 'karar', 10)

        # Saniyede bir karar ver
        self.timer = self.create_timer(1.0, self.karar_ver)

    def hiz_callback(self, msg):
        self.hiz = msg.data
        self.hiz_zamani = self.get_clock().now()

    def mesafe_callback(self, msg):
        self.mesafe = msg.data
        self.mesafe_zamani = self.get_clock().now()

    def karar_ver(self):
        # İki veri de hiç gelmediyse karar verme
        if self.hiz is None or self.mesafe is None:
            return

        # Son mesajdan beri kaç saniye geçti?
        simdi = self.get_clock().now()
        hiz_yasi = (simdi - self.hiz_zamani).nanoseconds / 1e9
        mesafe_yasi = (simdi - self.mesafe_zamani).nanoseconds / 1e9

        msg = String()

        # 2 saniyeden eski veri varsa güvenme, fren yap
        if hiz_yasi > 2.0 or mesafe_yasi > 2.0:
            msg.data = "FREN"
            self.karar_pub.publish(msg)
            self.get_logger().warn('Sensör verisi gelmiyor -> FREN')
            return

        hiz_durumu = hiz_kontrol(self.hiz, HIZ_LIMITI)
        engel_durumu = engel_karar(self.mesafe)
        karar = son_karar(hiz_durumu, engel_durumu)

        msg.data = karar
        self.karar_pub.publish(msg)

        self.get_logger().info(
            f'Hız: {self.hiz} ({hiz_durumu}) | '
            f'Engel: {self.mesafe} m ({engel_durumu}) -> {karar}')


def main(args=None):
    rclpy.init(args=args)
    node = KararNode()
    try:
        rclpy.spin(node)
    except KeyboardInterrupt:
        pass
    node.destroy_node()
    rclpy.shutdown()


if __name__ == '__main__':
    main()