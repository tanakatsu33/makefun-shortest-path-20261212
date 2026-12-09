import heapq
import os


def main():
    input_dir = os.environ.get('MAKEFUN_INPUT_DIR', '/input')
    output_dir = os.environ.get('MAKEFUN_OUTPUT_DIR', '/output')
    filename = next(name for name in os.listdir(input_dir) if name.endswith('.in'))
    with open(os.path.join(input_dir, filename), 'rb') as file:
        values = iter(map(int, file.read().split()))
    n = next(values)
    m = next(values)
    q = next(values)
    graph = [[] for _ in range(n + 1)]
    for _ in range(m):
        u = next(values)
        v = next(values)
        w = next(values)
        graph[u].append((v, w))

    groups = {}
    answers = ['-1'] * q
    for index in range(q):
        source = next(values)
        target = next(values)
        if source == target:
            answers[index] = '0'
            continue
        targets = groups.setdefault(source, {})
        targets.setdefault(target, []).append(index)

    distances = [0] * (n + 1)
    stamps = [0] * (n + 1)
    pop = heapq.heappop
    push = heapq.heappush
    for generation, (source, targets) in enumerate(groups.items(), 1):
        distances[source] = 0
        stamps[source] = generation
        heap = [(0, source)]
        while heap:
            distance, node = pop(heap)
            if distances[node] != distance:
                continue
            indices = targets.pop(node, None)
            if indices is not None:
                answer = str(distance)
                for index in indices:
                    answers[index] = answer
                if not targets:
                    break
            for neighbor, weight in graph[node]:
                candidate = distance + weight
                if stamps[neighbor] != generation or candidate < distances[neighbor]:
                    distances[neighbor] = candidate
                    stamps[neighbor] = generation
                    push(heap, (candidate, neighbor))

    with open(os.path.join(output_dir, filename[:-3] + '.out'), 'w') as file:
        file.write('\n'.join(answers) + ('\n' if q else ''))


if __name__ == '__main__':
    main()
