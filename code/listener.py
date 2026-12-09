#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import rospy
from std_msgs.msg import String


def callback(data):
    # 收到消息就自动调用这个函数，data.data 才是真正的字符串内容
    rospy.loginfo("I heard: [%s]", data.data)


def listener():
    rospy.init_node('listener', anonymous=True)
    rospy.Subscriber('chatter', String, callback)   # 订阅 chatter 话题
    rospy.spin()     # 挂住不退出，等消息来


if __name__ == '__main__':
    listener()
