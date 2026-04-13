from collections import deque


class LightweightAnomalyDetector:
    def __init__(self, max_points: int = 200):
        self.points = deque(maxlen=max_points)

    def score(self, amount: float, velocity: float) -> float:
        self.points.append((amount, velocity))
        if len(self.points) < 10:
            return 0.0

        amounts = [p[0] for p in self.points]
        velocities = [p[1] for p in self.points]
        amount_mean = sum(amounts) / len(amounts)
        velocity_mean = sum(velocities) / len(velocities)
        amount_std = (sum((x - amount_mean) ** 2 for x in amounts) / len(amounts)) ** 0.5 or 1.0
        velocity_std = (sum((x - velocity_mean) ** 2 for x in velocities) / len(velocities)) ** 0.5 or 1.0

        z_amount = abs((amount - amount_mean) / amount_std)
        z_velocity = abs((velocity - velocity_mean) / velocity_std)
        z = max(z_amount, z_velocity)
        return min(z / 5.0, 1.0)


detector = LightweightAnomalyDetector()
