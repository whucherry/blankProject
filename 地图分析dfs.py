#题目：列出陆地的数量

def count_contient(map):
    rows = len(map)
    cols = len(map[0])
    #新建一个对应数组
    visited = [[False]*cols for _ in range(rows)]
    count = 0

    def dfs(x,y):
        # 不可以超出边界或者已访问过点或者海洋点
        if x < 0 or x >= rows or y < 0 or y>= cols or map[x][y] ==0 or visited[x][y]:
            return None

        visited[x][y] = True

        direction = [(1,0),(-1,0),(0,1),(0,-1)]
        for dx,dy in direction:
            dfs(dx+x,dy+y)

    for i in range(rows):
        for j in range(cols):
            if map[i][j] == 1 and visited[i][j]== False: #同时满足未访问和陆地点开始
                dfs(i,j)
                count = count + 1
    return count


map_input = [
    [1,1,1,1,0],
    [1,1,1,0,0],
    [1,1,0,0,0],
    [0,0,0,1,1]
]

print(count_contient(map_input))
#print(type(map_input))
