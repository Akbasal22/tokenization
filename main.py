# str = "Hello, Dexter Morgan"

# byte_encoding = [ord(char) for char in str]
# utf_8_encoding = str.encode('utf-8')
# print(utf_8_encoding)
# print(list(utf_8_encoding))


string = 'Lorem ipsum dolor sit amet, consectetur adipiscing elit. Quisque faucibus mi id enim bibendum consectetur. Morbi id rutrum augue, sit amet tristique urna. Pellentesque mi nisi, vehicula ut purus laoreet, varius auctor lacus. Donec ut elementum felis. Integer sodales metus eu mi molestie elementum. Vivamus at orci quis libero sollicitudin malesuada. Quisque vitae mollis eros. Cras in urna nisl. Nunc nec justo fermentum enim laoreet ultrices. Aenean at quam id nisl egestas suscipit. Praesent ultricies purus eget mattis ultrices. Sed id eros nisl. Cras feugiat risus vel facilisis fermentum. Morbi at nunc pulvinar tellus pellentesque tempor sed at purus. Vestibulum dolor sapien, fringilla non odio non, accumsan elementum massa. Nam porttitor pulvinar ligula eget suscipit. Sed eleifend mauris sed rutrum efficitur. Aenean interdum laoreet nulla et mattis. Fusce eu ipsum condimentum, mattis neque id, laoreet tortor. Mauris tortor enim, feugiat id tellus vitae, aliquam efficitur sem. In hac habitasse platea dictumst. Mauris sit amet ante id nulla ullamcorper auctor. Etiam viverra ultrices varius. Curabitur quis magna vulputate, convallis tortor eget, ultrices nulla. Aenean commodo finibus metus ut elementum. Cras pulvinar, ligula non ultricies egestas, odio eros dictum mauris, nec efficitur odio velit vitae metus. Nam non imperdiet augue. Proin tempor vehicula pellentesque. Cras in scelerisque metus, nec volutpat odio. Vivamus vel felis dapibus, ornare ante at, lacinia metus. Vestibulum lobortis mi a nisl pellentesque cursus. Nulla vehicula, ex nec sollicitudin ullamcorper, risus urna aliquam ligula, non lobortis nulla justo quis risus. Phasellus nec commodo massa. Phasellus vehicula varius mi vitae suscipit. Phasellus id enim ligula. Suspendisse mi orci, venenatis et tempor posuere, vulputate sit amet ante. Phasellus congue ut nisi sit amet posuere. In massa diam, laoreet eu finibus eget, mattis at urna. Vestibulum a turpis interdum, gravida nunc quis, lacinia nibh. In eu laoreet lectus. Cras euismod in ligula vitae efficitur. Morbi congue condimentum lacus mattis posuere. Vestibulum ante ipsum primis in faucibus orci luctus et ultrices posuere cubilia curae; Duis eget tortor vel nibh placerat accumsan. Aenean cursus, lacus eget accumsan semper, lacus nulla fermentum diam, sed ornare metus nunc vitae nulla. Vestibulum mollis pellentesque nisl, non dapibus metus blandit vitae. Duis et condimentum justo, ut consectetur massa. Cras tellus neque, lacinia non laoreet ut, aliquet eu purus. Mauris mattis lacus sit amet augue lobortis consequat. Morbi dolor tortor, volutpat ac pulvinar vitae, tempus quis est. Sed vitae dui pulvinar, tincidunt dolor quis, consectetur augue. Quisque felis quam, auctor vitae dolor quis, efficitur iaculis sem.'

tokens = list(string.encode('utf-8'))

def get_pairs(list):
    counts = {}
    for pair in zip(list, list[1:]):
        counts[pair] = counts.get(pair, 0) + 1
    return counts


def merge(tokens, maximum, offset = 255):
    i = 0
    while i < len(tokens)-1:
        if tokens[i] == maximum[0] and tokens[i+1] == maximum[1]:
            tokens[i] = offset+1
            tokens.pop(i+1)
        else: i+=1
    return tokens

def byte_pair_encoding(str, epochs=20):
    offset = 255
    tokens = list(str.encode('utf-8'))
    merges = {}
    for _ in range(epochs):
        pairs = get_pairs(tokens)
        max_pair = max(pairs, key=pairs.get)
        merges[offset+1] = max_pair
        tokens = merge(tokens,max_pair, offset)
        offset+=1
    return tokens, merges


def create_vocab(merges):
    vocab = {idx: bytes([idx]) for idx in range(256)}
    for key, (x,y) in merges.items():
        vocab[key] = vocab[x] + vocab[y]
    return vocab

def decode(tokens, vocab):
    tokens = b"".join(vocab[idx] for idx in tokens )
    return tokens


def encode(text, merges):
    tokens = list(text.encode("utf-8"))
    merge_lookup = {pair: key for key, pair in merges.items()}
    changed = 1
    while changed:
        i = 0
        changed = 0
        while i < len(tokens)-1:
            pair = (tokens[i], tokens[i+1])
            if pair in merge_lookup:
                tokens[i] = merge_lookup[pair]
                tokens.pop(i+1)
                changed = 1
            else: i+=1
    return tokens
            

new_tokens, merges = byte_pair_encoding(string, 40)
vocab= create_vocab(merges)

print(decode(encode("Hello, Dexter Morgan :)", merges), vocab))