"""Pico Wの内蔵MPU6050からX軸加速度をリアルタイム表示する。"""
import time
from machine import I2C, Pin

# 内蔵MPU6050: I2C0, SCL=GP21, SDA=GP20, address=0x68
i2c = I2C(0, scl=Pin(21), sda=Pin(20), freq=400_000)
address = 0x68
# MPU6050をスリープ解除
i2c.writeto_mem(address, 0x6B, b"\x00")

WINDOW_SIZE = 10  # 10ms間隔で約100ms分
samples = []

while True:
    # X軸加速度レジスタ(0x3B)の符号付き16bit値。±2g設定では16384 LSB/g。
    data = i2c.readfrom_mem(address, 0x3B, 2)
    raw_x = (data[0] << 8) | data[1]
    if raw_x >= 0x8000:
        raw_x -= 0x10000
    x_g = raw_x / 16384
    samples.append(x_g)
    if len(samples) > WINDOW_SIZE:
        samples.pop(0)
    moving_average = sum(samples) / len(samples)
    print("X: %.3f g (avg: %.3f g)" % (x_g, moving_average))
    time.sleep_ms(10)
