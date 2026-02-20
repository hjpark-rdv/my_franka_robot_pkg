import gymnasium as gym

from . import agents


gym.register(
    id="My-Franka-Lift-Cube-v0",
    entry_point="isaaclab.envs:ManagerBasedRLEnv",
    kwargs={
        "env_cfg_entry_point": f"{__name__}.joint_pos_env_cfg:MyFrankaCubeLiftEnvCfg",
        "rsl_rl_cfg_entry_point": f"{agents.__name__}.rsl_rl_ppo_cfg:MyFrankaLiftPPORunnerCfg",
    },
    disable_env_checker=True,
)
