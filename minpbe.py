# this code is based on minpbe exercises of andrej karpathy

import regex as re

class BasicTokenizer:
    def __init__(self):
        return
    
    def train(self, text, vocab_size, verbose=False):
        tokens = list(text.encode("utf-8"))
        merges = {}
        count = 256
        while count < vocab_size:
            pairs = {}
            for pair in zip(tokens, tokens[1:]):
                pairs[pair] = pairs.get(pair, 0) + 1

            max_pair = max(pairs, key=pairs.get)
            merges[max_pair] = count
            count += 1
        self.merges = merges
        vocab = {idx:bytes([idx]) for idx in range(256)}
        for (x,y), key in self.merges.items():
            vocab[key] = vocab[x] + vocab[y]
        self.vocab = vocab
        
    def encode(self, text):
        tokens = list(text.encode("utf-8"))
        changed = 1
        while changed:
            i = 0
            changed = 0
            while i < len(tokens)-1:
                pair = (tokens[i], tokens[i+1])
                if pair in self.merges:
                    tokens[i] = self.merges[pair]
                    tokens.pop(i+1)
                    changed =1
                else : i+=1

        return tokens
    

    def decode(self, ids):
        text = b"".join(self.vocab[key] for key in ids)
        return text
    



class RegexTokenizer(BasicTokenizer):
    def __init__(self, pattern):
        super().__init__()
        self.pattern = pattern
        self.tok_regex = re.compile(self.pattern, flags=re.UNICODE ) ##why did re.VERBOSE fail?
        self.merges = {}
        self.vocab = {x: bytes([x]) for x in range(256)}
        
    def pretokenize(self, text):
        return self.tok_regex.findall(text)
    
    def count_pairs(self, chunks):
        pairs = {}
        for chunk in chunks:
            for pair in zip(chunk, chunk[1:]):
                pairs[pair] = pairs.get(pair, 0) + 1
        return pairs

    def train(self, text, vocab_size, verbose=False):
        chunks = self.pretokenize(text)
        for i in range(len(chunks)):
            chunks[i] = list(chunks[i].encode("utf-8"))


        #apply merges
        i = 256
        while i<vocab_size:
            #merge tokens
            pairs = self.count_pairs(chunks)
            max_pair = max(pairs, key=pairs.get)
            self.merges[max_pair] = i
            i+=1
            #should update chunks, so newly added tokens could also be merged
            for chunk in chunks:
                j = len(chunk) - 2
                while j >= 0:
                    if chunk[j] == max_pair[0] and chunk[j+1] == max_pair[1]:
                        chunk[j] = self.merges[max_pair]
                        chunk.pop(j+1)
                    j -= 1
            ##this could be faster if we keep the indexes of each and every pair in count_pairs(). but this will take a very huge memory space. again, this for chunk in chunks loop iterates through every token in every chunk. space vs speed tradeoff.

            ##chatgpt says priority queues and indexed pairs? how to implement?
        #update vocab
        for (x,y), key in self.merges.items():
            self.vocab[key] = self.vocab[x] + self.vocab[y]

    def encode(self, text):
        chunks = self.pretokenize(text)
        tokens = []
        for chunk in chunks:
            tokens.extend(super().encode(chunk)) ##difference between extend and append?
            print(tokens)
        return tokens
    
    def decode(self, tokens):
        return super().decode(tokens)
    


f = open('./swift.txt', 'r')
text = f.read()

GPT4_SPLIT_PATTERN = r"""'(?i:[sdmt]|ll|ve|re)|[^\r\n\p{L}\p{N}]?+\p{L}+|\p{N}{1,3}| ?[^\s\p{L}\p{N}]++[\r\n]*|\s*[\r\n]|\s+(?!\S)|\s+"""
    
regtokenizer = RegexTokenizer(GPT4_SPLIT_PATTERN)
regtokenizer.train(text, 300)
mytext = regtokenizer.encode("HEY every its me! Favorite Taylor Swiftie")
print(regtokenizer.decode(mytext))
