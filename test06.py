import os

# ==========================================
# GLOBAL / ANSI CODE
# ==========================================
BLACK = '\033[30m'
WHITE = '\033[37m'
GRAY = '\033[90m'
RED = '\033[31m'
GREEN = '\033[32m'
YELLOW = '\033[33m'
BLUE = '\033[34m'
MAGENTA = '\033[35m'
CYAN = '\033[36m'
BRIGHT_RED = '\033[91m'
RESET = '\033[0m'

COLOR_MAP = {
    'R': RED,
    'G': GREEN,
    'B': BLUE,
    'Y': YELLOW,
}

# ==========================================
# FLOOR DATA
# ==========================================
def init_floor_data():
    """動作確認用の1フロア分のマップを初期化する"""
    return [
        [
            [{"card_color": "B", "card_num": 5}, {"card_color": "R", "card_num": 1},
             {"card_color": "R", "card_num": 8}, {"card_color": "R", "card_num": 4},
             {"card_color": "R", "card_num": 8}],
            [{"card_color": "G", "card_num": 5}, {"card_color": "G", "card_num": 1},
             {"card_color": "Y", "card_num": 8}, {"card_color": "B", "card_num": 4},
             {"card_color": "B", "card_num": 8}],
            [{"card_color": "B", "card_num": 2}, {"card_color": "Y", "card_num": 2},
             {"card_color": "Y", "card_num": 4}, {"card_color": "B", "card_num": 1},
             {"card_color": "B", "card_num": 7}],
            [{"card_color": "G", "card_num": 2}, {"card_color": "G", "card_num": 6},
             {"card_color": "G", "card_num": 9}, {"card_color": "B", "card_num": 9},
             {"card_color": "B", "card_num": 1}],
            [{"card_color": "Y", "card_num": 9, "item": {"card_color": "R", "card_num": 7}},
             {"card_color": "Y", "card_num": 5}, {"card_color": "Y", "card_num": 3},
             {"card_color": "B", "card_num": 3}, {"card_color": "B", "card_num": 0}],
        ]
    ]


def show_game_rule():
    print("==========================================")
    print("              ゲームルール")
    print("==========================================")
    print("1. ★のゴールを目指す")
    print("2. W/A/S/Dで上下左右に移動する")
    print("3. 手札の色または数字が一致する隣接マスに移動できる")
    print("4. 移動先のカードと手札が交換される")
    print("5. Iキーで所持アイテムを使用し、手札を変更できる")
    print("6. ライフは3つ。敵との接触や詰みで1つ減る")
    print("7. ライフを失うとマップと手札が初期状態に戻る")
    print("8. Qキーでゲームを終了できる")
    print("==========================================\n")


def show_result(player, current_floor, result):
    print("\n==========================================")
    print("                ゲーム結果")
    print("==========================================")
    print("残りライフ:", player.hp)
    print("要した手数:", player.count_order)
    print("到達フロア:", current_floor)
    print("結果:", result)
    if result == "クリア":
        score = "S" if player.hp == 3 else "A" if player.hp == 2 else "B"
    else:
        score = "C"
    print("評価:", score)
    print("==========================================")


# ==========================================
# CLASSES
# ==========================================
class Character:
    def __init__(self, x=0, y=0):
        self.pos = [x, y]
        self.hp = 3

    def pos_update(self, dx, dy):
        self.pos[0] += dx
        self.pos[1] += dy

    def hp_update(self):
        self.hp -= 1


class Player(Character):
    def __init__(self, x=0, y=0):
        super().__init__(x, y)
        self.count_order = 0
        self.player_card = {"card_color": None, "card_num": None}

    def update_player_card(self, card_color, card_num):
        self.player_card["card_color"] = card_color
        self.player_card["card_num"] = card_num


class Enemy(Character):
    def __init__(self, x=0, y=0, enemy_range=None):
        super().__init__(x, y)
        self.enemy_range = enemy_range if enemy_range else []


class Dungeon:
    def __init__(self):
        self.floors = init_floor_data()
        self.current_floor = 1
        self.start_pos = [0, 2]
        self.goal_pos = [4, 4]

        # 動作確認用ルートを進める初期手札
        self.initial_hand = {"card_color": "B", "card_num": 5}

    def update_cell_card(self, x, y, card):
        self.floors[self.current_floor - 1][y][x] = card

    def get_map(self):
        return self.floors[self.current_floor - 1]

    def show_floor_data(self, player, enemies):
        grid = self.get_map()
        print(f"\n--- FLOOR {self.current_floor} (Goal: ★) ---")
        for y, row in enumerate(grid):
            row_str = ""
            for x, cell in enumerate(row):
                color = COLOR_MAP.get(cell["card_color"], WHITE)
                card_text = f'{cell["card_color"]}{cell["card_num"]}'

                if player.pos == [x, y]:
                    disp = f"{BRIGHT_RED}[ P ]{RESET}"
                elif any(enemy.pos == [x, y] for enemy in enemies):
                    disp = f"{MAGENTA}[ E ]{RESET}"
                elif [x, y] == self.goal_pos:
                    disp = f"{color}[ ★ ]{RESET}"
                elif "item" in cell:
                    disp = f"{CYAN}[ I ]{RESET}"
                else:
                    disp = f"{color}[{card_text:^3}]{RESET}"
                row_str += disp + " "
            print(row_str)
        print("------------------------------------------")

    def show_player_data(self, player, item_manager):
        card = player.player_card
        color_code = COLOR_MAP.get(card["card_color"], WHITE)
        card_text = f'{color_code}{card["card_color"]}{card["card_num"]}{RESET}'

        item_text = "なし"
        if item_manager.have_item and item_manager.item_card:
            item = item_manager.item_card
            item_code = COLOR_MAP.get(item["card_color"], WHITE)
            item_text = f'{item_code}{item["card_color"]}{item["card_num"]}{RESET}'

        print(
            f"手札: {card_text} | 所持アイテム: {item_text} | "
            f"手数: {player.count_order} | LIFE: {'♥ ' * player.hp}"
        )


class Item:
    def __init__(self):
        self.have_item = False
        self.item_card = None

    def stock_item(self, item_card):
        self.have_item = True
        self.item_card = dict(item_card)
        color_code = COLOR_MAP.get(item_card["card_color"], WHITE)
        item_text = f'{color_code}{item_card["card_color"]}{item_card["card_num"]}{RESET}'
        print(f"\n★ アイテム [{item_text}] を獲得しました。[I]で使用できます")

    def use_item(self, player):
        if not self.have_item or not self.item_card:
            print("\n>> 所持アイテムがありません。")
            return False

        player.update_player_card(
            self.item_card["card_color"],
            self.item_card["card_num"]
        )
        print("\n>> アイテムを使用しました。手札を変更しました。")
        self.have_item = False
        self.item_card = None
        return True


# ==========================================
# GAME LOGIC
# ==========================================
def can_move(player_card, target_cell):
    """手札の色または数字が一致すれば移動可能"""
    if player_card["card_color"] is None:
        return True
    return (
        player_card["card_color"] == target_cell["card_color"]
        or player_card["card_num"] == target_cell["card_num"]
    )


def check_can_move_somewhere(player, dungeon, enemies):
    """上下左右に移動可能なマスがあるか確認する"""
    x, y = player.pos
    grid = dungeon.get_map()
    height = len(grid)
    width = len(grid[0])
    directions = [(0, -1), (0, 1), (-1, 0), (1, 0)]

    for dx, dy in directions:
        nx, ny = x + dx, y + dy
        if 0 <= nx < width and 0 <= ny < height:
            if any(enemy.pos == [nx, ny] for enemy in enemies):
                continue
            if can_move(player.player_card, grid[ny][nx]):
                return True
    return False


def reset_to_start(player, dungeon, item_manager):
    """ライフを失ったときに初期状態へ戻す"""
    player.pos = list(dungeon.start_pos)
    player.update_player_card(
        dungeon.initial_hand["card_color"],
        dungeon.initial_hand["card_num"]
    )
    dungeon.floors = init_floor_data()
    item_manager.have_item = False
    item_manager.item_card = None


# ==========================================
# MAIN GAME LOOP
# ==========================================
def gameloop():
    dungeon = Dungeon()
    item_manager = Item()
    player = Player(*dungeon.start_pos)
    player.update_player_card(
        dungeon.initial_hand["card_color"],
        dungeon.initial_hand["card_num"]
    )

    # 敵は中央付近に固定。クリア用ルート上には配置しない。
    enemies = [Enemy(2, 2)]
    game_active = True
    result = "ゲームオーバー"

    show_game_rule()

    while game_active and player.hp > 0:
        dungeon.show_floor_data(player, enemies)
        dungeon.show_player_data(player, item_manager)

        if not check_can_move_somewhere(player, dungeon, enemies):
            print("\n【ダメージ】移動できるマスがありません（詰み）")
            player.hp_update()
            if player.hp <= 0:
                break
            print(">> 初期位置に戻ります。")
            reset_to_start(player, dungeon, item_manager)
            continue

        cmd = input("選択 (W/A/S/D:移動 | I:アイテム | Q:終了): ").strip().upper()

        if cmd == "Q":
            result = "中断"
            game_active = False
            break

        if cmd == "I":
            item_manager.use_item(player)
            continue

        directions = {
            "W": (0, -1),
            "A": (-1, 0),
            "S": (0, 1),
            "D": (1, 0),
        }
        if cmd not in directions:
            print(">> W / A / S / D / I / Q のいずれかを入力してください。")
            continue

        dx, dy = directions[cmd]
        nx = player.pos[0] + dx
        ny = player.pos[1] + dy
        grid = dungeon.get_map()

        if not (0 <= nx < len(grid[0]) and 0 <= ny < len(grid)):
            print(">> マップの外には移動できません。")
            continue

        if any(enemy.pos == [nx, ny] for enemy in enemies):
            print("\n【ダメージ】敵と接触しました！")
            player.hp_update()
            if player.hp <= 0:
                break
            print(">> 初期位置に戻ります。")
            reset_to_start(player, dungeon, item_manager)
            continue

        target_cell = grid[ny][nx]
        if not can_move(player.player_card, target_cell):
            print(">> 手札の色または数字が一致しないため移動できません。")
            continue

        # 移動先のカードと手札を交換する
        old_hand = dict(player.player_card)
        new_hand = dict(target_cell)
        new_hand.pop("item", None)

        if "item" in target_cell:
            item_card = target_cell.pop("item")
            item_manager.stock_item(item_card)

        player.update_player_card(
            new_hand["card_color"],
            new_hand["card_num"]
        )
        dungeon.update_cell_card(nx, ny, old_hand)
        player.pos = [nx, ny]
        player.count_order += 1

        if player.pos == dungeon.goal_pos:
            dungeon.show_floor_data(player, enemies)
            result = "クリア"
            game_active = False

    show_result(player, dungeon.current_floor, result)


if __name__ == "__main__":
    gameloop()