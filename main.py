from codrone_edu.drone import Drone
import time

drone = Drone()

async def handle_takeoff():
    pass
    drone.takeoff()

async def handle_landing():
    pass
    drone.land()

async def handle_move_forward():
    pass
    drone.go_distance("forward", 10, "cm")
    time.sleep(0.5)

async def handle_move_backward():
    pass
    drone.go_distance("backward", 10, "cm")
    time.sleep(0.5)

async def handle_move_left():
    pass
    drone.go_distance("left", 10, "cm")
    time.sleep(0.5)

async def handle_move_right():
    pass
    drone.go_distance("right", 10, "cm")
    time.sleep(0.5)

async def handle_move_up():
    pass
    drone.go_distance("up", 10, "cm")
    time.sleep(0.5)

async def handle_move_down():
    pass
    drone.go_distance("down", 10, "cm")
    time.sleep(0.5)

async def handle_turn_left():
    pass
    drone.turn(power=50, seconds=1)
    time.sleep(0.5)

async def handle_turn_right():
    pass
    drone.turn(power=-50, seconds=1)
    time.sleep(0.5)

def main():
    __cd.on_key("Space", handle_takeoff)
    __cd.on_key("Escape", handle_landing)
    __cd.on_key("w", handle_move_forward)
    __cd.on_key("s", handle_move_backward)
    __cd.on_key("a", handle_move_left)
    __cd.on_key("d", handle_move_right)
    __cd.on_key("ArrowUp", handle_move_up)
    __cd.on_key("ArrowDown", handle_move_down)
    __cd.on_key("ArrowLeft", handle_turn_left)
    __cd.on_key("ArrowRight", handle_turn_right)

if __name__ == "__main__":
  main()