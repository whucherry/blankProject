def make_car(maker,type,**car_info):
    """创建一个字典，其中包含我们知道的有关用户的一切"""
    profile = {}
    profile['car_maker'] = maker
    profile['car_type'] = type
    for key,value in car_info.items():
        profile[key] = value
    return profile
car = make_car('subru','outback',color='blue',tow_package='True')
print(car)