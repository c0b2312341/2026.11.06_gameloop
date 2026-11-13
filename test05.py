import random

# ANSIエスケープシーケンスによる文字色・スタイルの定義
COLOR_MAP = {
    'R': '\033[91m',  # 赤
    'G': '\033[92m',  # 緑
    'B': '\033[94m',  # 青
    'Y': '\033[93m',  # 黄
}
RESET = '\033[0m'
BOLD = '\033[1m'
COLORS = ['R', 'G', 'B', 'Y']
NUMBERS = [0, 1, 2, 3, 4, 5, 6, 7, 8, 9]

class UnoMazeGenerator:
    """確実にクリア可能なUNO迷路を自動生成し、検証用レイアウトも作成するクラス"""

    def __init__(self, size=5):
        self.size = size

    def generate_map(self, start_pos, goal_pos, initial_hand):
        # 1. すべてのマスをランダムなカードで一旦初期化
        grid = []
        for y in range(self.size):
            row = []
            for x in range(self.size):
                row.append({
                    'color': random.choice(COLORS),
                    'number': random.choice(NUMBERS)
                })
            grid.append(row)

        # 検証用の設計図グリッド（文字で状態を可視化するため）
        # '.' はその他、'S' はスタート、多様な文字や '.' で初期化
        debug_layout = [['.' for _ in range(self.size)] for _ in range(self.size)]
        
        start_x, start_y = start_pos
        goal_x, goal_y = goal_pos
        debug_layout[start_y][start_x] = 'S'
        debug_layout[goal_y][goal_x] = 'G'

        # 2. スタートからゴールへの「正解ルート（ゴールデンパス）」を確実に接続する
        cur_x, cur_y = start_x, start_y
        target_x, target_y = goal_x, goal_y
        
        current_card = initial_hand.copy()
        grid[cur_y][cur_x] = current_card.copy() # スタート位置のカード

        while (cur_x, cur_y) != (target_x, target_y):
            # 次に進む方向の決定（ゴールに近づく方向を優先）
            dx, dy = 0, 0
            if cur_x < target_x and random.random() < 0.5:
                dx = 1
            elif cur_x > target_x and random.random() < 0.5:
                dx = -1
            elif cur_y < target_y:
                dy = 1
            elif cur_y > target_y:
                dy = -1
            else:
                if cur_x != target_x:
                    dx = 1 if cur_x < target_x else -1
                else:
                    dy = 1 if cur_y < target_y else -1

            next_x = max(0, min(self.size - 1, cur_x + dx))
            next_y = max(0, min(self.size - 1, cur_y + dy))
            
            if (next_x, next_y) == (cur_x, cur_y):
                moves = [(0,1), (0,-1), (1,0), (-1,0)]
                m = random.choice(moves)
                next_x = max(0, min(self.size - 1, cur_x + m[0]))
                next_y = max(0, min(self.size - 1, cur_y + m[1]))

            cur_x, cur_y = next_x, next_y

            # メインルート上のマス（ただしスタート・ゴール地点以外）には '1' をマーク
            if (cur_x, cur_y) != (start_x, start_y) and (cur_x, cur_y) != (goal_x, goal_y):
                debug_layout[cur_y][cur_x] = '1'

            # そのマスを通れるように、現在のカードと「色」か「数字」を一致させる
            if random.random() < 0.5:
                grid[cur_y][cur_x]['color'] = current_card['color']
            else:
                grid[cur_y][cur_x]['number'] = current_card['number']
            
            current_card = grid[cur_y][cur_x].copy()

        # 残りの適当なマス（非ルート）を視覚的に分かりやすくするためデバッグレイアウトにランダム文字（例: 'x' や '-' など）を入れてもOKですが、
        # ご要望の通り「メインルートを1、スタートまでをS、ゴールをG、そのほかは適当に」反映させます。
        for y in range(self.size):
            for x in range(self.size):
                if debug_layout[y][x] == '.':
                    # そのほかのマスは適当な文字（例: '-' や '?'）で埋める
                    debug_layout[y][x] = '-'

        return grid, debug_layout


class UnoMazeGame:
    def __init__(self, custom_grid, debug_layout, initial_hand, start_pos=(0, 0), goal_pos=None, max_steps=25):
        self.grid = [[cell.copy() for cell in row] for row in custom_grid]
        self.debug_layout = debug_layout
        self.size = len(self.grid)
        self.max_steps = max_steps
        
        self.player_hand = initial_hand.copy()
        self.player_x, self.player_y = start_pos
        
        # スタート時の床と手札のスワップ処理
        start_cell_card = self.grid[self.player_y][self.player_x]
        old_hand = self.player_hand.copy()
        self.player_hand = start_cell_card.copy()
        self.grid[self.player_y][self.player_x] = old_hand

        self.goal_x, self.goal_y = goal_pos if goal_pos else (self.size - 1, self.size - 1)
        self.steps_left = max_steps

    def display_board(self):
        print("\n" + "="*50)
        h_c = self.player_hand['color'].upper()
        h_n = self.player_hand['number']
        colored_hand = f"{COLOR_MAP.get(h_c, '')}{h_c}{h_n}{RESET}"
        
        print(f"残り手数: {self.steps_left} | 現在地: ({self.player_x}, {self.player_y}) | ゴール: ({self.goal_x}, {self.goal_y})")
        print(f"プレイヤーの手札: [{colored_hand}]")
        print("="*50)
        
        # 1. 迷路本体（カード情報）の表示
        print("【 迷路マップ（カード配置） 】")
        print("    " + " ".join([f"[{x}]" for x in range(self.size)]))
        for y in range(self.size):
            row_str = f"[{y}]  "
            for x in range(self.size):
                cell = self.grid[y][x]
                c = cell['color'].upper()
                n = cell['number']
                colored_text = f"{COLOR_MAP.get(c, '')}{c}{n}{RESET}"
                
                if x == self.player_x and y == self.player_y:
                    row_str += f"{BOLD}@{colored_text}{RESET} "
                elif x == self.goal_x and y == self.goal_y:
                    row_str += f"G{colored_text} "
                else:
                    row_str += f" {colored_text}  "
            print(row_str)
            
        print("-" * 50)
        
        # 2. 検証用レイアウト（S, G, 1, その他）の表示
        print("【 検証用ルート構造 (S:スタート, G:ゴール, 1:メインルート, -:その他) 】")
        print("    " + " ".join([f"[{x}]" for x in range(self.size)]))
        for y in range(self.size):
            row_str = f"[{y}]  "
            for x in range(self.size):
                marker = self.debug_layout[y][x]
                if x == self.player_x and y == self.player_y:
                    row_str += f" @   "
                else:
                    row_str += f" {marker}   "
            print(row_str)
        print("="*50)

    def can_move(self, target_card):
        same_color = (self.player_hand['color'].upper() == target_card['color'].upper())
        same_number = (self.player_hand['number'] == target_card['number'])
        return same_color or same_number

    def move_player(self, dx, dy):
        new_x = self.player_x + dx
        new_y = self.player_y + dy
        
        if not (0 <= new_x < self.size and 0 <= new_y < self.size):
            print("その方向には移動できません（マップ外です）")
            return False
            
        target_card = self.grid[new_y][new_x]
        
        if self.can_move(target_card):
            old_hand = self.player_hand.copy()
            self.player_hand = target_card.copy()
            self.grid[new_y][new_x] = old_hand
            
            self.player_x = new_x
            self.player_y = new_y
            self.steps_left -= 1
            print("移動成功！ 手札と床のカードが入れ替わりました。")
            return True
        else:
            h_c, h_n = self.player_hand['color'].upper(), self.player_hand['number']
            t_c, t_n = target_card['color'].upper(), target_card['number']
            print(f"進行不能！ 色も数字も一致していません（手札:[{h_c}{h_n}] vs 床:[{t_c}{t_n}]）")
            return False

    def play(self):
        print("自動生成された『ダイブ・ザ・サイバー』迷路（検証ビュー付き）へようこそ！")
        
        while self.steps_left > 0:
            self.display_board()
            
            if self.player_x == self.goal_x and self.player_y == self.goal_y:
                print("ゴール（機密データ）に到達しました！ ゲームクリア！")
                return

            cmd = input("移動方向 (w, s, a, d / q:終了): ").strip().lower()
            if cmd == 'q':
                print("ゲームを終了します。")
                break
            elif cmd == 'w':
                self.move_player(0, -1)
            elif cmd == 's':
                self.move_player(0, 1)
            elif cmd == 'a':
                self.move_player(-1, 0)
            elif cmd == 'd':
                self.move_player(1, 0)
            else:
                print("無効な入力です。w, a, s, d のいずれかを入力してください。")
                
        if self.steps_left <= 0:
            print("手数が尽きました……！ 敗北です。")

if __name__ == "__main__":
    # === 【事前設定変数】 ===
    GRID_SIZE = 10            # 正方形のサイズ (例: 5x5)
    START_POS = (0, 0)       # スタート座標 (x, y)
    GOAL_POS = (9, 9)        # ゴール座標 (x, y)
    INITIAL_HAND = {'color': 'R', 'number': 0} # プレイヤーの初期手札
    MAX_STEPS = 100           # 制限手数
    # ========================

    print("確実にクリアできる迷路と検証レイアウトを生成中...")
    generator = UnoMazeGenerator(size=GRID_SIZE)
    generated_grid, debug_layout = generator.generate_map(start_pos=START_POS, goal_pos=GOAL_POS, initial_hand=INITIAL_HAND)
    
    # ゲーム起動
    game = UnoMazeGame(
        custom_grid=generated_grid,
        debug_layout=debug_layout,
        initial_hand=INITIAL_HAND,
        start_pos=START_POS,
        goal_pos=GOAL_POS,
        max_steps=MAX_STEPS
    )
    game.play()