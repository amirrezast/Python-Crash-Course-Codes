import re
from Euler_Functions import choose

cards_num = {
    "T": 10,
    "J": 11,
    "Q": 12,
    'K': 13,
    "A": 1
}
cards_value = {
    "T": 10,
    "J": 11,
    "Q": 12,
    "K": 13,
    "A": 14
}

cards = {
    2: ["H", "D", "C", "S"],
    3: ["H", "D", "C", "S"],
    4: ["H", "D", "C", "S"],
    5: ["H", "D", "C", "S"],
    6: ["H", "D", "C", "S"],
    7: ["H", "D", "C", "S"],
    8: ["H", "D", "C", "S"],
    9: ["H", "D", "C", "S"],
    "T": ["H", "D", "C", "S"],
    "J": ["H", "D", "C", "S"],
    "Q": ["H", "D", "C", "S"],
    "K": ["H", "D", "C", "S"],
    "A": ["H", "D", "C", "S"]
}


def hand_kind_value(hand_):
    kind_value = {}
    for h in hand_:
        if h[-1] not in kind_value.keys():
            kind_value[h[-1]] = [h[0]]
        else:
            kind_value[h[-1]] += [h[0]]
    return kind_value


def royal_flush(a):
    if len(hand_kind_value(a).keys()) == 1:
        values = []
        for val in hand_kind_value(a).values():
            for v in val:
                values.append(v)
        print(values)
        if {"A", "Q", "K", "J", "T"} == set(values):
            return 1000
        else:
            return False
    else:
        return False


def straight_flush(a):
    if len(hand_kind_value(a).keys()) == 1:
        s = 0
        values_num = []
        for val in hand_kind_value(a).values():
            for v in val:
                values_num.append(int(cards_num.get(v, v)))
        values_num.sort()
        flag = True
        for i in range(1, 5):
            if values_num[i] - values_num[i - 1] != 1:
                flag = False
                break
        if flag:
            worth = []
            for val in hand_kind_value(a).values():
                for v in val:
                    worth.append(int(cards_value.get(v, v)))
            return 900 + sum(worth)
        else:
            return False
    else:
        return False


def four_of_kind(a):
    for four in choose(a, 4):
        if four[0][0] == four[1][0] == four[2][0] == four[3][0]:
            wor = [four[0][0], four[1][0], four[2][0], four[3][0]]
            worth = []
            for w in wor:
                worth.append(int(cards_value.get(w, w)))
            return 800 + sum(worth)
    return False


def full_house(a):
    for three in choose(a, 3):
        if three[0][0] == three[1][0] == three[2][0]:
            wor = [three[0][0], three[1][0], three[2][0]]
            worth = []
            for w in wor:
                worth.append(int(cards_value.get(w, w)))
            other = list(set(a) ^ set(three))
            if other[0][0] == other[1][0]:
                return 700 + sum(worth)
    return False


def flush(a):
    if len(hand_kind_value(a).keys()) == 1:
        worth = []
        for val in hand_kind_value(a).values():
            for v in val:
                worth.append(int(cards_value.get(v, v)))
        return 600 + sum(worth)
    else:
        return False


def straight(a):
    values_num = []
    for val in hand_kind_value(a).values():
        for v in val:
            values_num.append(int(cards_num.get(v, v)))
    values_num.sort()
    flag = True
    for i in range(1, 5):
        if values_num[i] - values_num[i - 1] != 1:
            flag = False
            break
    if flag:
        worth = []
        for val in hand_kind_value(a).values():
            for v in val:
                worth.append(int(cards_value.get(v, v)))
        return 500 + sum(worth)
    else:
        return False


def three_of_kind(a):
    for three in choose(a, 3):
        if three[0][0] == three[1][0] == three[2][0]:
            wor = [three[0][0], three[1][0], three[2][0]]
            worth = []
            for w in wor:
                worth.append(int(cards_value.get(w, w)))
            return 400 + sum(worth)
    return False


def tow_pairs(a):
    for tow in choose(a, 2):
        other = list(set(a) ^ set(tow))
        if tow[0][0] == tow[-1][0]:
            wor_1 = [tow[0][0], tow[1][0]]
            worth_1 = []
            for w in wor_1:
                worth_1.append(int(cards_value.get(w, w)))
            for t in choose(other, 2):
                if t[0][0] == t[-1][0]:
                    wor_2 = [tow[0][0], tow[1][0]]
                    worth_2 = []
                    for w2 in wor_2:
                        worth_2.append(int(cards_value.get(w2, w2)))
                    worth = max(sum(worth_1), sum(worth_2))
                    return 300 + worth
    return False


def one_pairs(a):
    for tow in choose(a, 2):
        if tow[0][0] == tow[-1][0]:
            wor = [tow[0][0], tow[1][0]]
            worth = []
            for w in wor:
                worth.append(int(cards_value.get(w, w)))
            return 200 + sum(worth)
    return False


def highest_card(a):
    worth = []
    for val in hand_kind_value(a).values():
        for v in val:
            worth.append(int(cards_value.get(v, v)))
    worth.sort()
    return worth


with open('files/p054_poker.txt') as hands:
    poker_hands = hands.read()
poker_hands = poker_hands.rstrip()
poker_listed = re.split("\n", poker_hands)
print(poker_listed)

win_a = 0
win_b = 0
for hand in poker_listed:
    hand_list = hand.split()
    hand_a = hand_list[:5]
    hand_b = hand_list[5:]
    s_a = 0
    s_b = 0
    if royal_flush(hand_a):
        s_a += royal_flush(hand_a)
    elif straight_flush(hand_a):
        s_a += straight_flush(hand_a)
    elif four_of_kind(hand_a):
        s_a += four_of_kind(hand_a)
    elif full_house(hand_a):
        s_a += full_house(hand_a)
    elif flush(hand_a):
        s_a += flush(hand_a)
    elif straight(hand_a):
        s_a += straight(hand_a)
    elif three_of_kind(hand_a):
        s_a += three_of_kind(hand_a)
    elif tow_pairs(hand_a):
        s_a += tow_pairs(hand_a)
    elif one_pairs(hand_a):
        s_a += one_pairs(hand_a)

    if royal_flush(hand_b):
        s_b += royal_flush(hand_b)
    elif straight_flush(hand_b):
        s_b += straight_flush(hand_b)
    elif four_of_kind(hand_b):
        s_b += four_of_kind(hand_b)
    elif full_house(hand_b):
        s_b += full_house(hand_b)
    elif flush(hand_b):
        s_b += flush(hand_b)
    elif straight(hand_b):
        s_b += straight(hand_b)
    elif three_of_kind(hand_b):
        s_b += three_of_kind(hand_b)
    elif tow_pairs(hand_b):
        s_b += tow_pairs(hand_b)
    elif one_pairs(hand_b):
        s_b += one_pairs(hand_b)
    n = -1
    while True:
        if s_a > s_b:
            print(hand_a, s_a, hand_b, s_b)
            win_a += 1
            break
        elif s_b > s_a:
            print(hand_b, s_b, hand_a, s_a)
            win_b += 1
            break
        else:
            s_a += highest_card(hand_a)[n]
            s_b += highest_card(hand_b)[n]
            n -= 1

print(win_a)

################################
################################
