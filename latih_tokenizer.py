import sentencepiece as spm

# 1. Melatih model tokenizer BPE
print("Melatih Tokenizer BPE...")
spm.SentencePieceTrainer.train(
    input='corpus.txt', 
    model_prefix='tokenizer_bpe', 
    vocab_size=300, # Ukuran vocabulary kecil untuk corpus 2000 kata
    model_type='bpe'
)

# 2. Melatih model tokenizer Unigram
print("Melatih Tokenizer Unigram...")
spm.SentencePieceTrainer.train(
    input='corpus.txt', 
    model_prefix='tokenizer_unigram', 
    vocab_size=300,
    model_type='unigram'
)

print("Pelatihan tokenizer selesai! File tokenizer_bpe.model dan tokenizer_unigram.model telah dibuat.")