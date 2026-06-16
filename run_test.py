import gymnasium
import gymnasium_env

env = gymnasium.make('gymnasium_env/GridWorld-v0', render_mode='human')
obs, info = env.reset()

for i in range(20):
    action = env.action_space.sample()
    obs, reward, terminated, truncated, info = env.step(action)

    if terminated or truncated:
        env.reset()

env.close()