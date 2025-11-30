from cgi import maxlen
from pickle import BUILD

import numpy as np

from keras import Sequential
from keras.src.preprocessing.text import Tokenizer
from keras.src.utils import pad_sequences
from tensorflow.python.keras.layers import Embedding,LSTM,Dense


class BuildTool:
    @staticmethod
    def build_tokenizer(texts,max_token_num=2000):
        """
        按照空格分词，构建tokenizer并将其转为int序列
        :param texts: 输入文本列表（每个元素都是一个空格分割的句子）
        :param max_token_num: 最大的token数量
        :return:
        """
        #初始化Tokenizer，按照空格分词，限制最大词汇量
        tokenizer = Tokenizer(num_words=max_token_num,split=" ")
        #替换换行符为自定义结束token（这里用,<END>表示文本解释）   这个文本没有换行符 所以没用到
        processed_texts=[text.replace("\n","<END>")for text in texts]
        #拟合文本，构建词表
        tokenizer.fit_on_texts(processed_texts)
        #将文本转为int
        sequences = tokenizer.texts_to_sequences(processed_texts)
        return  tokenizer , sequences

    @staticmethod
    def build_dataset(sequences,window_size=3):
        """"
        构建序列预测数据集（输入窗口序列，输出下一个token）
        sequences: 文本的int序列列表
        window_size: 输入窗口大小（自定义）
        """
        X = [] #输入特征（窗口序列）
        y = [] #标签
        for seq in sequences:
        #对每个句子大的序列，滑动窗口生成样本
            for i in range(window_size,len(seq)):
                    #输入：前windo_size个token
                input_seq = seq[i-window_size:i]
                #标签：下一个token
                label = seq[i]
                X.append(input_seq)
                y.append(label)
        #转换为numpy数组
        X = np.array(X)
        y = np.array(y)
        #标签转为one-hot编码（适配分类任务）
        return X,y

    @staticmethod
    def build_model(vocab_size,input_set_length,embedding_dim=16,lstm_units=32):
        """
        构建文本预测模型：Embedding ->LSTM -> Dense
        :param vocab_size: 词汇表大小
        :param embedding_dim: 词嵌入维度 （将token转为稠密向量的维度）
        :param lstm_units: LSTM 单元数
        :param input_set_length: 输入序列的固定长度（即窗口大小）

        """
        model = Sequential([
            Embedding(input_dim=vocab_size,output_dim=embedding_dim,input_length=input_set_length),
            LSTM(units=lstm_units,),
            Dense(units=vocab_size,activation='softmax')
        ])
        #编译模型：优化器选adam，损失函数用交叉熵（适配one-hot标签）
        model.compile(optimizer='adam',loss='sparse_categorical_crossentropy',metrics=['accuracy'])
        return model
    @staticmethod
    def train_model(model,X,y,epochs,batch_size=8):
        model.fit(X,y,epochs=epochs,batch_size=batch_size)
        return model

    @staticmethod
    def predict_next_word(model,tokenizer,prefix,window_size):
        """"
        根据前缀预测下一个词
        prefix：输入前缀（如"深度 学习"）
        window_size: 输入窗口小大（需要和训练一致）
        """
        prefix_seq =tokenizer.texts_to_sequences([prefix])[0]#把前缀转化为int序列
        prefix_seq=prefix_seq[-window_size:] #截取最后window_size个token（与窗口训练一致）
        prefix_seq=pad_sequences([prefix_seq],maxlen=window_size)[0]#补全长度
        prefix_seq=np.expand_dims(prefix_seq,axis=0)#转为模型输入格式
        pred_probs=model.predict(prefix_seq,verbose=0)[0]#预测概率分布
        pred_token_idx=np.argmax(pred_probs)#取最大概率的token
        pred_word = tokenizer.index_word.get(pred_token_idx,"<UNK>")#未知词返回
        return pred_word
    @staticmethod
    def generate_text(model,tokenizer,prefix,window_size,max_len=5):
        """"
        循环生成多个token（文本生成）
        max_len: 生成的token数量
        """
        current_text=prefix
        for i in range(max_len):
            next_word = BuildTool.predict_next_word(model,tokenizer,prefix,window_size)
            if next_word == "<END>":
                break
            current_text += " "+next_word
        return current_text




if __name__=="__main__":
    # 步骤1：准备数据（从你提供的文本中提取句子列表）
    texts = [
        "我 喜欢 深度 学习",
        "深度 学习 改变 世界",
        "机器 学习 很 有 趣",
        "人工 智能 应用 很 广泛",
        "我们 明天 去 上班",
        "程序 设计 很 有 趣",
        "天气 很 好",
        "天气 不 太 好",
        "今天 心情 不错",
        "明天 可能 会 下雨",
        "我们 在 学习 深度 学习",
        "模型 训练 需要 数据",
        "数据 越 多 效果 越 好",
        "我 喜欢 学习 新 知识",
        "程序 员 每天 写 代码",
        "代码 写 多了 会 进步",
        "学习 让 人 变 得 更 强大",
        "深度 学习 模型 很 强大",
        "自然 语言 处理 很 有 趣",
        "我们 一 起来 学习",
        "你 今天 心情 怎么样",
        "机器 学习 和 深度 学习 有 关系",
        "优化 模型 需要 耐心",
        "人工 智能 技术 发展 很 快",
        "程序 设计 是 一 门 艺术",
        "今天 适合 学习",
        "明天 继续 努力"
    ]

    # 步骤2：构建分词
    tokenizer, sequences = BuildTool.build_tokenizer(texts, max_token_num=2000)
    vocab_size = len(tokenizer.word_index) + 1  # 词汇表大小（+1是因为Tokenizer从1开始索引）
    print("词汇表大小：", vocab_size)

    # 步骤3：构建数据集（窗口大小设为3）
    window_size = 3
    X, y = BuildTool.build_dataset(sequences, window_size=window_size)
    print("数据集形状：X=", X.shape, " y=", y.shape)

    # 步骤4：构建模型
    model = BuildTool.build_model(vocab_size=vocab_size,input_set_length=window_size)
    # model.summary()

    # 步骤5：训练模型
    model = BuildTool.train_model(model, X, y, epochs=30, batch_size=4)

    # 步骤6：预测下一个词（输入前缀"深度 学习"）
    prefix = "深度 学习"
    next_word = BuildTool.predict_next_word(model, tokenizer, prefix, window_size)
    print(f"前缀“{prefix}”的下一个预测词：{next_word}")

    # 步骤7：循环生成文本（基于前缀"深度 学习"生成5个token）
    generated_text = BuildTool.generate_text(model, tokenizer, prefix, window_size, max_len=5)
    print(f"生成的文本：{generated_text}")