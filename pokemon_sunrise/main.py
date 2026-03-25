#!/usr/bin/env python3
"""
宝可梦：晨曦地区 - 主入口
Pokemon: Sunrise Region

一个简易的宝可梦风格回合制RPG游戏
"""

import sys
import os

# 添加项目根目录到路径
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from game import Game


def main():
    """主函数"""
    print("=" * 50)
    print("  宝可梦：晨曦地区")
    print("  Pokemon: Sunrise Region")
    print("=" * 50)
    print()
    print("正在启动游戏...")
    print()
    
    try:
        game = Game()
        game.run()
    except KeyboardInterrupt:
        print("\n游戏已退出")
    except Exception as e:
        print(f"游戏发生错误: {e}")
        import traceback
        traceback.print_exc()
        input("\n按 Enter 键退出...")


if __name__ == '__main__':
    main()
