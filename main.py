from codrone_edu.drone import Drone
import time

drone = Drone()

CONST_POWER = 50
CONST_DURATION = 0.05
SLEEP_DURATION = 0.1

async def handle_takeoff():
    drone.takeoff()

async def handle_landing():
    drone.land()

async def handle_move_forward():
    drone.go(direction="forward", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_move_backward():
    drone.go(direction="backward", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_move_left():
    drone.go(direction="left", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_move_right():
    drone.go(direction="right", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_move_up():
    drone.go(direction="up", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_move_down():
    drone.go(direction="down", power=CONST_POWER, duration=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_turn_left():
    drone.turn(power=CONST_POWER, seconds=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

async def handle_turn_right():
    drone.turn(power=-CONST_POWER, seconds=CONST_DURATION)
    time.sleep(SLEEP_DURATION)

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