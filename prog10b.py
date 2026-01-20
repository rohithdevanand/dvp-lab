map_width=20
map_height=10

map_grid=[['.' for _ in range(map_width)]for _ in range(map_height)]
point_of_intrest=[(4,3),(6,8),(1,3)]

for point in point_of_intrest:
    x,y=point
    
    if 0<=x<map_width and 0<=y<map_height:
        map_grid[y][x]='x'

print('simple ascii map')
for row in map_grid:
    print(''.join(row))