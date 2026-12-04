import unittest
from env import DeliveryEnv


class DeliveryTests(unittest.TestCase):
    def test_delivery_requires_destination(self):
        env = DeliveryEnv()
        env.reset()
        _, reward, done, info = env.step(3)
        self.assertFalse(done)
        self.assertFalse(info['success'])
        self.assertEqual(reward, -4)
        for _ in range(4):
            env.step(1)
        _, reward, done, info = env.step(3)
        self.assertTrue(done)
        self.assertTrue(info['success'])
        self.assertEqual(reward, 20)
        with self.assertRaises(RuntimeError):
            env.step(3)

    def test_battery_and_charging(self):
        env = DeliveryEnv(battery_capacity=2)
        env.reset()
        env.step(1)
        env.step(1)
        env.step(1)
        self.assertEqual((env.position, env.battery), (2, 0))
        env.step(2)
        self.assertEqual(env.battery, 2)
        env.step(1)
        self.assertEqual((env.position, env.battery), (3, 1))

    def test_timeout_and_invalid_action(self):
        env = DeliveryEnv(horizon=1)
        env.reset()
        for action in (-1, 4, True, 1.0):
            with self.assertRaises(ValueError):
                env.step(action)
        self.assertEqual(env.steps, 0)
        _, _, done, info = env.step(0)
        self.assertTrue(done)
        self.assertTrue(info['truncated'])
        self.assertFalse(info['success'])
