
class Twitter:
    def __init__(self):
        self.tweets = defaultdict(list)
        self.following = defaultdict(set)
        self.time = 0

    def postTweet(self, userId: int, tweetId: int) -> None:
        self.time += 1
        self.tweets[userId].append((self.time, tweetId))

    def getNewsFeed(self, userId: int) -> List[int]:
        authors = self.following[userId] | {userId}
        heap = []

        # Start with the newest tweet from each author.
        for author in authors:
            tweets = self.tweets.get(author)
            if tweets:
                index = len(tweets) - 1
                timestamp, tweet_id = tweets[index]
                heap.append((-timestamp, tweet_id, author, index))

        heapq.heapify(heap)
        feed = []

        while heap and len(feed) < 10:
            _, tweet_id, author, index = heapq.heappop(heap)
            feed.append(tweet_id)

            # Add the next older tweet from the same author.
            if index > 0:
                index -= 1
                timestamp, older_tweet_id = self.tweets[author][index]
                heapq.heappush(heap, (-timestamp, older_tweet_id, author, index))

        return feed

    def follow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].add(followeeId)

    def unfollow(self, followerId: int, followeeId: int) -> None:
        self.following[followerId].discard(followeeId)