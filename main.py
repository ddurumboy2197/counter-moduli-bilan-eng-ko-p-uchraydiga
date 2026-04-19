from collections import Counter

def eng_ko_p_uchraydigan_element(ro_yhat):
    counter = Counter(ro_yhat)
    return counter.most_common(1)[0][0]

ro_yhat = [1, 2, 2, 3, 3, 3, 4, 4, 4, 4]
print(eng_ko_p_uchraydigan_element(ro_yhat))  # Chiqaradi: 4
