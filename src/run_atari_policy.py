import os
import torch
import gymnasium as gym
import ale_py
from stable_baselines3 import PPO  # or DQN/A2C/etc.
from stable_baselines3.common.env_util import make_atari_env
from stable_baselines3.common.vec_env import VecFrameStack
import argparse
import cv2

parser = argparse.ArgumentParser(description="Run Atari policy")
parser.add_argument("model_path", type=str, help="Path to the trained model")
parser.add_argument("game_id", type=str, help="Atari game ID")


if __name__ == "__main__":
    args = parser.parse_args()
    print(f"Using model from: {args.model_path}")


    # register Atari environments
    gym.register_envs(ale_py)

    # Create an env that matches how you trained (preprocessing + frame stack)
    env = make_atari_env(
        args.game_id,
        n_envs=1,
        seed=0,
        env_kwargs={"render_mode": "rgb_array"},  # for rendering ourselves
    )
    env = VecFrameStack(env, n_stack=4)

    # Load your trained model (zip file saved by SB3)
    device = "cuda" if torch.cuda.is_available() else "cpu"
    model = PPO.load(args.model_path, device=device)

    # Rollout
    obs = env.reset()
    while True:
        action, _ = model.predict(obs, deterministic=True)
        # obs, reward, terminated, truncated, info = env.step(action)
        # if terminated or truncated:
        #     obs = env.reset()
        step = env.step(action)
        frame = env.render()
        resized = cv2.resize(frame, (800, 600))
        cv2.imshow("Atari Frame", resized)
        if cv2.waitKey(100) & 0xFF == ord('q'):
            break

        print(f"typed step: {step}")
