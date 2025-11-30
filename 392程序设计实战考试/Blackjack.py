import random

from fontTools.misc.cython import returns


class Card:
    def __init__(self,rank):
        self.rank = rank
        self.value = 0

    #计算点数
        if rank in ["J", "Q", "K"]:
            self.value = 10
        elif rank == "A":
            self.value = 11  # 初始按11算，后续根据总点数自动转换
        else:
            self.value = int(rank)
    def __str__(self):
        return f"{self.rank}"


class Player:
    """玩家/庄家类，处理手牌和计算"""
    def __init__(self,name):
        self.name =name
        self.cards = []


    def add_card(self,card):
        """抽一张手牌加入"""
        self.cards.append(card)

    def calculate_points(self):
        """计算当前总点数"""
        total = sum(card.value for card in self.cards)
        #处理A的情况：如果总点数》21，将A的11转化为1
        aces = sum(1 for card in self.cards if card.rank == "A")
        while total >21 and aces >0:
            total -=10
            aces -=1
        return total
    def show_cards(self):
        """"展示手牌"""
        cards_str = " ".join (str(card)for card in self.cards)
        return f"{self.name}的手牌{cards_str}，当前点数:{self.calculate_points()}"

class BlackjackGame:
    """"21点控制类"""
    def __init__(self):
        ranks=["A","2","3","4","5","6","7","8","9","10","J","Q","K"]
        self.deck= [Card(rank) for rank in ranks]
        random.shuffle(self.deck)

    #初始化玩家
        self.player = Player("玩家")
        self.dealer = Player("庄家")

    def deal_initial_card(self):
        """初始发两张牌"""
        for _ in range(2):
            self.player.add_card(self.deck.pop())
            self.dealer.add_card(self.deck.pop())

    def check_blackjack(self):
        """检查初始手牌是否为Blackjack（21点）"""
        player_points=self.player.calculate_points()
        dealer_points=self.dealer.calculate_points()
        if player_points == 21 and dealer_points == 21:
            print("双方都是Blackjack，平局")
            return True
        elif player_points == 21:
            print("玩家是Blackjack，玩家获胜")
            return True
        elif dealer_points == 21:
            print("庄家是Blackjack，玩家失败")
            return True
        return False
    def player_turn(self):
        """"玩家回合：选择抽牌/停"""
        while True:
            print("\n" + self.player.show_cards())
            if self.check_blackjack() > 21:
                print("玩家爆牌！失败")
                return False
            choice = input("请选择：Y:抽牌/N:停牌")
            if choice == "Y":
                self.player.add_card(self.deck.pop())
            elif choice == "N":
                print("玩家停止抽牌")
                return True
            else:
                print("输入错误，请输入Y/N")
    def dealer_turn(self):
        """庄家回合：自动抽牌直到点数>=17"""
        while self.dealer.calculate_points()<17:
            print("庄家点数不足17，继续抽牌...")
            self.dealer.add_card(self.deck.pop())
            print(self.dealer.show_cards())
        if self.dealer.calculate_points() > 21:
            print("庄家爆牌! 玩家获胜")
            return False
        return True

    def determine_winner(self):
        """"最终比较点数判断胜负"""
        player_points=self.player.calculate_points()
        dealer_points=self.dealer.calculate_points()
        if player_points > dealer_points:
            print("玩家获胜！")
        elif player_points < dealer_points:
            print("庄家获胜")
        else:
            print("平局")

    def start_game(self):
        """"启动游戏流程"""
        print("===简化版21点游戏开始===")
        #初始发牌
        self.deal_initial_card()
        #展示初始手牌
        print(self.player.show_cards())
        print(self.dealer.show_cards())

        #检查Blackjack
        if self.check_blackjack():
            return
        #玩家回合
        if not self.player_turn():
            return
        if not self.dealer_turn():
            return
        self.determine_winner()

# 测试代码
if __name__ == "__main__":
    # 启动一局游戏
    game = BlackjackGame()
    game.start_game()

