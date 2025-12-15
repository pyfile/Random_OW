import numpy as np
from typing import Tuple, List, Optional


class PositionSelector:
    """位置随机选择器"""

    def __init__(self, seed: Optional[int] = None):
        """
        初始化选择器

        Args:
            seed: 随机种子，用于结果可复现
        """
        if seed is not None:
            np.random.seed(seed)
        self.tank_list = [
            "D.VA",
            "Orisa",
            "Ramattra",
            "Doomfist",
            "Zarya",
            "Mauga",
            "Junker Queen",
            "Winston",
            "Wrecking Ball",
            "Reinhardt",
            "Sigma",
            "Roadhog",
            "Hazard"
        ]
        self.atk_list = [
            "Hanzo",
            "Cassidy",
            "Echo",
            "Bastion",
            "Soldier: 76",
            "Freja",
            "Torbjörn",
            "Venture",
            "Vendetta",
            "Reaper",
            "Pharah",
            "Genji",
            "Junkrat",
            "Tracer",
            "Symmetra",
            "Sojourn",
            "Mei",
            "Ashe",
            "Sombra",
            "Widowmaker"
        ]
        self.sup_list = [
            "Illari",
            "Lúcio",
            "Ana",
            "Baptiste",
            "Brigitte",
            "Wuyang",
            "Juno",
            "Lifeweaver",
            "Zenyatta",
            "Moira",
            "Kiriko"
        ]

    def select(self, count_a: int, count_b: int, count_c: int) -> Tuple[List[int], List[int], List[int]]:
        """
        坦克，输出，支援三个位置进行随机抽取

        Args:
            count_a: 坦克位置需要抽取的数量（0或1）
            count_b: 输出位置需要抽取的数量（0, 1或2）
            count_c: 支援位置需要抽取的数量（0, 1或2）

        Returns:
            包含三个列表的元组，分别为坦克、输出、支援位置抽取的数字

        Raises:
            ValueError: 当输入的数量不符合规则时
        """
        # 参数验证
        if count_a not in [0, 1]:
            raise ValueError("坦克位置只能抽取0或1个数")
        if count_b not in [0, 1, 2]:
            raise ValueError("输出位置只能抽取0, 1或2个数")
        if count_c not in [0, 1, 2]:
            raise ValueError("支援位置只能抽取0, 1或2个数")

        # A位置：从1-13中抽取
        tmp_a = self._select_from_range(1, 13, count_a)
        result_a = list([self.tank_list[i-1] for i in tmp_a])
        # B位置：从1-20中抽取
        tmp_b = self._select_from_range(1, 20, count_b)
        result_b = list([self.atk_list[i-1] for i in tmp_b])
        # C位置：从1-11中抽取
        tmp_c = self._select_from_range(1, 11, count_c)
        result_c = list([self.sup_list[i-1] for i in tmp_c])
        return result_a, result_b, result_c

    def _select_from_range(self, start: int, end: int, count: int) -> List[int]:
        """
        从指定范围内随机抽取不重复的数字

        Args:
            start: 起始数字（包含）
            end: 结束数字（包含）
            count: 抽取数量

        Returns:
            抽取的数字列表
        """
        if count == 0:
            return []

        # 使用numpy.random.choice进行无放回抽样
        available_numbers = np.arange(start, end + 1)
        selected = np.random.choice(available_numbers, size=count, replace=False)

        return selected.tolist()


# 使用示例
if __name__ == "__main__":
    selector = PositionSelector()

    # 示例：A抽1个，B抽2个，C抽1个
    result_a, result_b, result_c = selector.select(count_a=1, count_b=2, count_c=2)

    print(f"坦克位置抽取结果: {result_a}")
    print(f"输出位置抽取结果: {result_b}")
    print(f"支援位置抽取结果: {result_c}")