from typing import List, Deque
from collections import deque

class KhansAlgorithm:
    def topo_sort(self, nodes: List[List[int]]) -> List[int]:
        n = len(nodes)
        # Create a list to store the 'in' count of edges of each node
        inCount = [0] * n

        # Calculate the in of each node
        for i in range(n):
            for j in nodes[i]:
                inCount[j] += 1

        
        # Create a queue to store nodes with in count 0
        nodesInCountZero = deque()

        # Add all nodes with in count 0 to the queue
        for i in range(n):
            if inCount[i] == 0:
                nodesInCountZero.append(i)

        # Perform topological sorting
        result = []
        while nodesInCountZero:
            node = nodesInCountZero.pop()
            result.append(node)
            for edge in nodes[node]:
                inCount[edge] -= 1
                if(inCount[edge]) == 0:
                    nodesInCountZero.append(edge)
        
        # Return the sorted nodes
        return result


if __name__ == "__main__":
    # nodes[node] = list of nodes that have an edge from node
    # example: nodes[2] = edges from 2 to 0 and 2 to 3
    nodes = [[], [0], [0, 3], [0, 1], [0, 1], [0, 2]]
    k = KhansAlgorithm()

    print(k.topo_sort(nodes))