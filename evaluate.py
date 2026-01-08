from stable_baselines3 import PPO
from ml.env import RacingEnv

model = PPO.load("drivatar_ai")
env = RacingEnv()

obs, _ = env.reset()

step = 0
MAX_STEPS = 3000

while step < MAX_STEPS:
    action, _ = model.predict(obs)
    obs, reward, done, _, _ = env.step(action)

    step += 1
    if step % 100 == 0:
        print(f"Step {step} | x = {obs[0]:.2f}")

    if done:
        print("✅ AI finished the race!")
        break
else:
    print("⚠ AI did not finish (timeout)")
