class Solution:
    def networkDelayTime(self, times: list[list[int]], n: int, k: int) -> int:
        adj = [[] for _ in range(n+1)]
        for u,v,w in times :
            adj[u].append((v,w))
        dist = [float('inf')]*(n+1)
        dist[k]= 0
        pq = [(0,k)]
        while pq:
            d,u = heapq.heappop(pq)
            if d > dist[u]:
                continue 
            for v , weight in adj[u]:
                new_dist = d + weight 
                if new_dist < dist[v]:
                    dist[v]= new_dist
                    heapq.heappush(pq,(new_dist,v))
            ans = max(dist[1:])
        if ans == float('inf'):
            return -1
        return ans 
                            