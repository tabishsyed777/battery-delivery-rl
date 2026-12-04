"""A delivery route with a battery budget and charging station."""


class DeliveryEnv:
    # 0=left, 1=right, 2=charge, 3=deliver
    def __init__(self, horizon=12, battery_capacity=6):
        if horizon < 1 or battery_capacity < 2:
            raise ValueError('invalid horizon or capacity')
        self.horizon, self.capacity = horizon, battery_capacity
        self.done = True

    def reset(self, seed=None):
        del seed  # deterministic environment; kept for a common interface
        self.position, self.battery, self.steps, self.done = 0, self.capacity, 0, False
        return self._observation()

    def _observation(self):
        return (self.position, self.battery, self.horizon - self.steps)

    def step(self, action):
        if self.done:
            raise RuntimeError('reset required')
        if type(action) is not int or action not in range(4):
            raise ValueError('action must be 0, 1, 2, or 3')
        reward, success = -1, False
        if action in (0, 1):
            target = self.position + (-1 if action == 0 else 1)
            if self.battery and 0 <= target <= 4:
                self.position, self.battery = target, self.battery - 1
            else:
                reward -= 2
        elif action == 2:
            if self.position == 2:
                self.battery = self.capacity
                reward -= 1
            else:
                reward -= 2
        elif self.position == 4:
            reward, success = 20, True
        else:
            reward -= 3
        self.steps += 1
        self.done = success or self.steps == self.horizon
        return self._observation(), reward, self.done, {'success': success, 'truncated': self.done and not success}
