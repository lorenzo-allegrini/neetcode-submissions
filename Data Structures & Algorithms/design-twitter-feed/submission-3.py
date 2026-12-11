class Twitter:

    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.tweets[userId].append((self.time, tweetId))
        self.time += 1

    def getNewsFeed(self, userId: int) -> List[int]:
        self.following[userId].add(userId)
        heap = []
        
        for author in self.following[userId]:
            tweets = self.tweets.get(author)
            if tweets:
                index = len(tweets) - 1
                timestamp, tweet_id = tweets[index]
                heap.append((-timestamp, tweet_id, author, index))

        heapq.heapify(heap)
        feed = []   

        while len(feed) < 10 and heap:
            _, tweet, author, index = heapq.heappop(heap)
            feed.append(tweet)

            if index > 0:
                index -= 1
                time, tweet = self.tweets[author][index]
                heapq.heappush(heap, (-time, tweet, author, index))
        
        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)
        
