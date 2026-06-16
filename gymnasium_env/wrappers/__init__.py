from gymnasium_env.wrappers.clip_reward import ClipReward
from gymnasium_env.wrappers.discrete_actions import DiscreteActions
from gymnasium_env.wrappers.reacher_weighted_reward import ReacherRewardWrapper
from gymnasium_env.wrappers.relative_position import RelativePosition
from gymnasium.envs.registration import register

register(
    id='gymnasium_env/GridWorld-v0',
    entry_point='gymnasium_env.envs.gridworld_env:GridWorldEnv',
)

register(
    id='gymnasium_env/Stabilizer-v0',
    entry_point='gymnasium_env.envs.stabilizer_env:StabilizerEnv',
)