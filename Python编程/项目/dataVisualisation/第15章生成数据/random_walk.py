from random import choice

class RandomWalk():
    #一个生成随机漫步数据的类
    def __init__(self,num_points=5000):
        #初始化随机漫步的属性
        self.num_points = num_points
        #所有随机漫步都始于（0，0）
        self.x_values = [0]
        self.y_values = [0]
    def fill_work(self):
        #计算随机漫步包含的所有点
        #不断漫步，直到列表达成指定的长度
        while len(self.x_values) < self.num_points:
            x_step = self.get_step()
            y_step = self.get_step()
            # 拒绝原地踏步
            if x_step == 0 and y_step == 0:
                continue
            # 计算下一个点的x和y值
            next_x = self.x_values[-1] + x_step
            next_y = self.y_values[-1] + y_step
            self.x_values.append(next_x)
            self.y_values.append(next_y)
    def get_step(self):
            #决定前进方向以及沿着这个方向前进的距离
            direction = choice([1,-1])
            distance = choice([0,1,2,3,4])
            self.step = distance*direction
            return self.step

#15-4改进的随机漫步
#加大y_dis的值，图的纵轴变化会变大；加大x_dis的值，图的横轴变化会变大；
#x_direction和 y_direction如果没有-1的选项,漫步的点没有向左和向下的方向,即图表最终呈现为右上方移动
#15-5重构