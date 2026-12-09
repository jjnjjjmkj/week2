#!/usr/bin/env python3
# -*- coding: utf-8 -*-
import rospy
from std_msgs.msg import String


def talker():
    # 创建发布者：往 chatter 话题发 String 类型消息，队列长度 10
    pub = rospy.Publisher('chatter', String, queue_size=10)

    # 初始化节点；anonymous=True 会给节点名加随机后缀，允许开多个同名节点
    rospy.init_node('talker', anonymous=True)

    rate = rospy.Rate(10)          # 10 Hz，每秒发 10 次

    while not rospy.is_shutdown():
        hello_str = "hello world %s" % rospy.get_time()
        rospy.loginfo(hello_str)   # 打印到自己的终端
        pub.publish(hello_str)     # 真正发出去
        rate.sleep()               # 按 10Hz 的节奏睡一下


if __name__ == '__main__':
    try:
        talker()
    except rospy.ROSInterruptException:
        pass
