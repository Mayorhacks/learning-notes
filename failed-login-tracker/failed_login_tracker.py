def countFailures(attempts):
    counts = {}
    for name, success in attempts:
        if not success:
            counts[name] = counts.get(name, 0) + 1
    return counts


def findSuspicious(counts, limit):
    suspicious = []
    for name, number in counts.items():
        if number >= limit:
            suspicious.append(name)
    return suspicious


def displayReport(counts, suspicious, limit):
    print('Failed attempts:')
    for name, number in counts.items():
        print(name + ': ' + str(number))
    for name in suspicious:
        print('ALERT: ' + name + ' has ' + str(limit) + ' or more failed attempts')


attempts = [('ade', False), ('bola', True), ('ade', False),
            ('chidi', False), ('ade', False), ('bola', False)]
limit = 3

counts = countFailures(attempts)
suspicious = findSuspicious(counts, limit)
displayReport(counts, suspicious, limit)
