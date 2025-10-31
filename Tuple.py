# player position one a grid (x, y)
player_position = (10, 20)
cursor_position = (50, )
empty_tuple = ()
player_position_3d = (10, 20, 15) # x, y, z

print(f"player_position_3d: {player_position}")
print(f"cursor_position_3d: {cursor_position}")
print(f"Empty tuple is at {empty_tuple}")
print(f"3D PLayer position is at {player_position_3d}")
print(f"3d PLayer x position is at {player_position_3d[0]}")


for index in range(4):
    print(f"index: {index}: {player_position_3d[index]}")

new_player_position_3d = (player_position_3d[0] + 5, player_position_3d[1], player_position_3d[2])
print(f"new_player_position_3d: {new_player_position_3d}")

player_position_3d = (player_position_3d[0] + 5, player_position_3d[1], player_position_3d[2])
print(f"player_position_3d: {player_position_3d}")