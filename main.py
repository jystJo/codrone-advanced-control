from codrone_edu.drone import Drone
import time

drone = Drone()

async def handle_takeoff():
  pass
  drone.takeoff()

async def handle_move_forward():
  pass
  drone.go_distance("forward", 10, "cm")
  time.sleep(0.5)

def main():
  __cd.on_key("Space", handle_takeoff)
  __cd.on_key("w", handle_move_forward)

if __name__ == "__main__":
  main()