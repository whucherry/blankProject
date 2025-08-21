#自动生成标签
from die import Die
import pygal
#创建2个D6骰子
die_1 = Die()
die_2 = Die()
die_3 = Die()
#掷多次骰子，并将结果存储在一个列表中
results = []
for roll_num in range(1000):
    result = die_1.roll() + die_2.roll()+die_3.roll()
    results.append(result)
#分析结果
frequencies = []
max_result = die_1.num_sides + die_2.num_sides+die_3.num_sides
for value in range(3,max_result+1):
    frequnency = results.count(value)
    frequencies.append(frequnency)
#print(frequencies)
#对结果进行可视化
hist = pygal.Bar()
hist.title = "Results of rolling three D6 1000 times."
hist.x_labels = []
for i in range(3,max_result+1):
    hist.x_labels.append(i)
#print(hist.x_labels)
hist.x_title = "Result"
hist.y_title = "Frequency of Result"
hist.add('D6+D6',frequencies)
hist.render_to_file('15-8.svg')

