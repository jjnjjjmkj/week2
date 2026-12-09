#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import rospy
from geometry_msgs.msg import Twist


def draw_circle():
    # 初始化节点
    rospy.init_node('draw_circle', anonymous=True)

    # 发布者：发到小乌龟的速度话题
    pub = rospy.Publisher('/turtle1/cmd_vel', Twist, queue_size=10)

    rate = rospy.Rate(10)          # 10 Hz，每秒发 10 次

    # 构造一个 Twist 消息，一次设好，循环里反复发
    vel = Twist()
    vel.linear.x = 1.0             # 前进速度 1 m/s
    vel.linear.y = 0.0
    vel.linear.z = 0.0
    vel.angular.x = 0.0
    vel.angular.y = 0.0
    vel.angular.z = 1.0            # 转向角速度 1 rad/s

    while not rospy.is_shutdown():
        pub.publish(vel)           # 周期性发布
        rate.sleep()


if __name__ == '__main__':
    try:
        draw_circle()
    except rospy.ROSInterruptException:
        pass
