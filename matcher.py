"""Python adaptation of Walther (2026), Section 4, Figures 4 and 6."""
EPS = ('eps',)

def lit(c): return ('lit', c)
def alt(a, b): return ('alt', a, b)
def seq(a, b): return ('seq', a, b)
def star(a): return ('star', a)

def dagger(r, c):
    """Return remaining expressions after consuming one character (Fig. 4)."""
    k = r[0]
    if k == 'eps': return []
    if k == 'lit': return [EPS] if r[1] == c else []
    if k == 'alt': return dagger(r[1], c) + dagger(r[2], c)
    if k == 'star': return [seq(x, r) for x in dagger(r[1], c)]
    p, s = r[1:]
    if p[0] == 'eps': return dagger(s, c)
    if p[0] == 'lit': return [s] if p[1] == c else []
    if p[0] == 'alt': return dagger(seq(p[1], s), c) + dagger(seq(p[2], s), c)
    if p[0] == 'seq': return dagger(seq(p[1], seq(p[2], s)), c)
    return dagger(s, c) + [seq(x, r) for x in dagger(p[1], c)]

def matches(expressions, word):
    """Try alternatives in depth-first order (Fig. 6)."""
    for r in expressions:
        k = r[0]
        if k == 'eps': ok = not word
        elif k == 'lit': ok = word == r[1]
        elif k == 'alt': ok = matches([r[1], r[2]], word)
        elif k == 'star':
            ok = not word or matches([seq(x, r) for x in dagger(r[1], word[0])], word[1:])
        else:
            p, s = r[1:]
            if not word: ok = matches([p], '') and matches([s], '')
            elif p[0] == 'eps': ok = matches([s], word)
            elif p[0] == 'lit': ok = p[1] == word[0] and matches([s], word[1:])
            elif p[0] == 'alt': ok = matches([seq(p[1], s), seq(p[2], s)], word)
            elif p[0] == 'seq': ok = matches([seq(p[1], seq(p[2], s))], word)
            else:
                ok = matches([s], word) or matches([seq(x, r) for x in dagger(p[1], word[0])], word[1:])
        if ok: return True
    return False

ZERO, ONE, A, B = map(lit, '01ab')
EXAMPLES = {
    '01*0': seq(ZERO, seq(star(ONE), ZERO)),
    '(ab|a)*aba': seq(star(alt(seq(A,B), A)), seq(A,seq(B,A))),
    '(a|b)*': star(alt(A,B)),
}
if __name__ == '__main__':
    for pattern, words in [('01*0',['00','010','0110','101','']), ('(ab|a)*aba',['abaaba','aba','ab',''])]:
        print('Regex:', pattern)
        for word in words:
            print(repr(word), 'Accepted' if matches([EXAMPLES[pattern]], word) else 'Rejected')
