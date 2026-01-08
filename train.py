from stable_baselines3 import PPO
from ml.env import RacingEnv

env = RacingEnv()

model = PPO(
    "MlpPolicy",
    env,
    verbose=1,
    learning_rate=0.0003,
    gamma=0.99,
    n_steps=2048,
    batch_size=64
)

model.learn(total_timesteps=500_000)
model.save("drivatar_ai")

print("✅ Training complete.")
