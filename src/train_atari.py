import torch
import gymnasium as gym
from stable_baselines3 import PPO
from stable_baselines3.common.env_util import make_atari_env
from stable_baselines3.common.vec_env import VecFrameStack, SubprocVecEnv
import os
import gymnasium
import ale_py
import inflection

# register Atari environments
gymnasium.register_envs(ale_py)

GAME_ID = os.getenv("GAME_ID", "ALE/SpaceInvaders-v5")
GAME_NAME = os.getenv("GAME_NAME", inflection.underscore(str.split(GAME_ID, "/")[-1].split("-")[0]))
N_ENVS = int(os.getenv("N_ENVS", 1))
BATCH_SIZE_MULTIPLIER = int(os.getenv("BATCH_SIZE_MULTIPLIER", 2))
BATCH_SIZE = N_ENVS * BATCH_SIZE_MULTIPLIER
N_STEPS = int(os.getenv("N_STEPS", 2048))
VERSION = os.getenv("VERSION", "0.0.0")
TIMESTEPS = int(os.getenv("TIMESTEPS", 1_000_000))

def main():

    # Create N_ENVS parallel environments with Atari preprocessing
    env = make_atari_env(GAME_ID, n_envs=N_ENVS, seed=0, vec_env_cls=SubprocVecEnv)
    env = VecFrameStack(env, n_stack=4)

    model = PPO(
        policy="CnnPolicy",
        env=env,
        learning_rate=2.5e-4,
        n_steps=N_STEPS,
        batch_size=BATCH_SIZE,
        n_epochs=4,
        gamma=0.99,
        gae_lambda=0.95,
        clip_range=0.1,
        ent_coef=0.01,
        verbose=1,
        device="cuda" if torch.cuda.is_available() else "cpu",
        tensorboard_log=f"/tmp/logs/ppo_{GAME_NAME}_tensorboard"
    )

    print(f"model device: {model.device}")

    try:
        model.learn(total_timesteps=TIMESTEPS)
    except Exception as e:
        print("Error during training:", e)
    finally:
        env.close()
        model.save(f"/tmp/outputs/ppo_{GAME_NAME}_{VERSION}.zip")

if __name__ == "__main__":
    main()