

# NumPy

## 【前言】NumPy 的定义与核心功能

**NumPy**（Numerical Python）是 Python 中用于科学计算的核心库，提供高效的多维数组对象（`ndarray`）和矩阵运算功能*2**3*。其核心优势包括：

1. **高性能计算**：底层用 C 语言实现，支持向量化操作，比纯 Python 列表快数十倍*1*。
2. **多维数组**：支持任意维度的数组（如标量、向量、矩阵、张量），例如三维数组的形状可表示为shape=(m,n,p)*s**ha**p**e*=(*m*,*n*,*p*)。
3. 数学工具：涵盖线性代数、傅里叶变换、随机数生成等数学函数。

主要用途

1. 数值计算
   - 矩阵运算：例如矩阵乘法C=A⋅B*C*=*A*⋅*B*，求逆矩阵A−1*A*−1等*4*。
   - 数值积分、微分方程求解。
2. 数据处理与分析
   - 支持数组切片、索引、广播机制，便于数据清洗和转换。
3. 机器学习基础
   - 为 TensorFlow、PyTorch 等框架提供底层数据结构和计算支持

## Numpy 入门：

为什么要用Numpy数组结构为不是python本身的列表？

1. 列表list的元素在内存是分散存储，而NumPy数组存储在一个连续的内存中。numpy数组遍历比列表list更高效。对连续的地址寻址比对分散的地址寻址更快

2. 因为连续存储，可以连续加载多个浮点数到寄存器，从而利用CPU的多核，并行计算。（寄存器：cpu的一个部件，临时存放一些数据，cpu做运算，从寄存器里面取数据）

   X

numpy学习起点：ndarray(N-dimensional array object)（n维数组对象），多维数组 和 ufunc（universal function object）（通用函数对象）对数组进行处理的函数

### 创建ndarray

#### 创建一维数组的几种方式：

```python
np.arange(10)  		# array([0, 1, 2, 3, 4, 5, 6, 7, 8, 9])

np.arange(0, 10, 2)		# array([0, 2, 4, 6, 8])

线性空间：

开始和结束包括的

np.linspace（开始，结束，总数）

把开始 结束 之间，生成总数个一维数组，两两之间的差是一样的

np.linspace(0, 10, 15)      # 结果是在[0, 10]之间划分出15个等值数列

python的list转成numpy的数组

np.array

\# 1. list -> ndarray 

a = np.array([1, 2, 3])  # 将list[1, 2, 3]转换为ndarray

 \# 2. ndarray -> list

l = list(a)

type(l)    # list      
```



####  创建二维数组的几种方式：

```python
c = np.array([[1, 2, 3], [4, 5, 6]])

a.shape  # (3,)

c.shape  # (2, 3)
```



#### 创建三维数组：

```python
d = np.array([[[1, 2, 3],[4, 5, 6]], [[7, 8, 9],[10, 11, 12]]])

\# 坐标轴axis的概念: 1维数组axis就是0，2维数组axis最多就是0，1。  3维数组axis最多就是0，1，2



这些展示的都是ndarray的属性

查看 numpy里元素的数据类型

d.dtye   #dtype（int32）

查看数组的维度

d.ndim #

查看数组的形状

d.shape #（2，2，3）
```



#### 其他创建数组的函数，zeros，ones，empty

```python
# zeros: 创建全是0的ndarray； ones：创建全是1的ndarray

\# empty：创建没有初始值的ndarray

\# 这些函数只需要传入 表示shape的tuple

print(np.zeros(10))

print(np.zeors((3,6))

print(np.empty((2,3,2))

\# empty和0值不完全一样，未初始化的值可能包括内存里的垃圾值，给新数组填充数据时，才使用此函数

 
```

```python
# full:根据给定数组的形状，和数据n，创建一个全n数组

\# ones_like：根据给定数组的形状和数据类型创建一个全1数组

\# zeros_like：根据给定数组的形状和数据类型创建一个全0数组

\# empty_like： 根据给定数组的形状和数据类型创建一个无填充值的数组


```



### ndarray的数据类型

dtype是将ndarray内存储的数据解释为特定数据类型，属于元数据(metadata)（关于数据的数据）

数据类型是NumPy能与其他系统灵活交互数据的来源，直接映射内存/硬盘。int32：32个bits存储的整数（4字节）；float64：64个bits存储的浮点数（8字节）。

一般ndarray，里面装的数据，是同一个类型的，和python 的列表区别很大

uint8：8bit：1个byte（内存格子最小的单位）

二进制 0/1

1bytes = 8bits

0000 0001 256 无符号整数 0-255     有符号整数 $-128—127$

0111 1111  127  1000 0000 -128

| 无符号位的整数 | 有符号整数 |
| -------------- | ---------- |
| 00  0          | 00  0      |
| 01  1          | 01 1       |
| 10  2          | 10  -2     |
| 11  3          | 11  -1     |

 0000 1010   0101 0101  0101 0000  1010 1010



16 = 1 + 5 + 10



1010   二进制->十进制 $1*2^3 + 0*2^2 + 1*2^1 + 0*2^0 = 10$ 

​						1bit：0/1    2**8=256   unit8：0-255

NumPy的常用数据类型：

| 类型         | 类型代码 | 说明                                                         |
| ------------ | -------- | ------------------------------------------------------------ |
| int8, uint8  | i1, u1   | 有符号和无符号的8位（1个字节）整型                           |
| int16,uint16 | i2, u2   | 有符号和无符号的16位（2个字节）整型                          |
| int32,uint32 | i4, u4   | 有符号和无符号的32位（4个字节）整型                          |
| int64,uint64 | i8, u8   | 有符号和无符号的64位（8个字节）整型                          |
| float16      | f2       | 半精度浮点数                                                 |
| float32      | f4或f    | 标准的单精度浮点数。与C的float兼容                           |
| float64      | f8或d    | 标准的双精度浮点数。与C的double和Python的float对象兼容       |
| bool         | ?        | 存储True和False值的布尔类型                                  |
| object       | 0        | 任意python对象                                               |
| bytes_       | S        | 固定长度的ASCII字符串类型（每个字符1个字节）。例如，要创建一个长度为10的字符串，应使用'S10' |
| unicode_     | U        | 固定长度的Unicode类型（字节数由平台决定）；与字符串的指定语法一样（如‘U10’） |

类型转换：通过ndarray的astype方法可以将数组从一种数据类型转换或投射成另一种数据类型：



```
# 整数数组 -> 浮点数数组
arr = np.array([1,2,3,4,5])
print(arr.dtype)
 
float_arr = arr.astype(np.float64)
print(float_arr)
print(float_arr.dtype)
 
# 浮点数数组 -> 整数数组
arr = np.array([3.7,-1.2,-2.6,0.5,12.9,10.1])
print(arr)
print(arr.astype(np.int32))
 
# 字符串数组 -> 浮点数数组
numeric_strings = np.array(["1.25","-9.6","42"], dtype=np.bytes_)
print(numeric_strings.astype(float))
 
# 一个数组的类型 -> 另一个数组的类型
int_array = np.arange(10)
float_array = np.array([.22, .27, .357, .38, .44, .5], dtype=np.float64)
print(int_array.astype(float_array.dtype))
 
# 即使新的数据类型与旧的数据类型相同，调用astype也总会创建一个新的数组
 
```

 NumPy要求数组中的元素必须是相同类型和大小的元素组成的集合。

np.array([1, 'abc', {1: 2}])

但是这中写法也是正确的，这时数组就成了一个引用数组，即object的集合，结果是array([1, 'abc', {1: 2}], dtype一旦使用 dtype=object，每个元素都成了一个 Python 对象的引用，而不是原始的 C语言 数值类型。这意味着：

无法使用矢量化计算（vectorization）

速度大幅下降，和普通 Python 列表差不多

内存布局变得不连续，影响缓存命中率e=object) （影响运行效率）

 建议：

\1. 建议NumPy中只存放相同类型的元素

\2. 每一个维度中的元素数量应该是固定的

\3. ndarray实际上是C语言实现的，所以数组元素数量实际上是固定不可变的

### **重塑数组：reshape**

```python
多数情况下，无须复制任何数据，就能将数组从一个形状转换为另一个形状。只需向数组的实例方法reshape传入表示新形状的元组即可实现。

例子：

arr = np.arange(8)

print(arr)

print(arr.reshape((4,2))

\# 可以重塑多维数组

print(arr.reshape((4,2)).reshape((2,4))

\# 传入的形状维度中的一个值可以是-1，它表示该维度的大小由数据本身推断而来

arr = np.arange(15)

print(arr.reshape((5,-1))

 数组的shape属性（形状属性）是一个元组，可以将其传给reshape

other_arr = np.ones((3,5))

print(other_arr.shape)

print(arr.reshape(other_arr.shape))

 如果需要对数组进行转置（行和列换一下），可以使用T或者transpose函数都可以做到

arr.T

np.transpose(arr)
```



### ndarray的属性

ndarray的常见属性

```python
\1. T属性，让矩阵转置——但是原来的矩阵不会发生变化，当n小于2的时候返回原数组

#当ndim（维度）小于2的时候 .T返回原数组  ->a.T== a （全是true）

arr_3d.T #axis=0  axis=1 axis=2 ->两个轴以上的数组（轴的数量==维度（ndim）；.T所有轴做一个倒转 axis= 0，1，2 ->2，1，0
从索引上去理解：arr.T： for 索引行i，列 ->arr[i][j]==arr.T[j][i]
#原始的：shape（a1，a2，a3）  .T后的shap 就变成了（a3，a2，a1)

\2. data属性：表示数组中的数据从哪里开始的一个缓冲区对象，这里的结果就是一个内存地址

\3. dtype属性：ndarray中元素的具体类型，比如int64（这个结果随计算机不同而不同）
arr_3d.atpye #dtype('int32')
\4. flags属性：数组在内存中的相关信息

C_CONTIGUOUS : True     以行优先row-major的方式存放数组——坐标轴的编号从小到大进行存放

F_CONTIGUOUS : False    以列优先column-major的方式存放数组

假设有一个二维数组 

a11 a12 a13

a21 a22 a23

当C_CONTIGUOUS : True的时候，在内存中线性存放的结果是a11 a12 a13 a21 a22 a23
在内存中线性存放的结果  按地址 从低到高（一个内存数组，从左往右是a11 a12 a13 a21 a22 a23  按行去 线性排布：地址从低到高

当F_CONTIGUOUS : True的时候，在内存中线性存放的结果是a11 a21 a12 a22 a13 a23

#默认是按行排的
row_major order （按行在内存排布）C_CONTIGUOUS：true F_CONTIGUOUS : false
colum_major order (按列在内存排序)F_CONTIGUOUS : true
F_CONTIGUOUS ： true

```

 

二维数组中，列方向使用axis=1来表示，行方向以axis=0表示

创数组的时候可以指定 按行或者列排布  order参数 

如下：

```python
c = np.array([[1, 2, 3], [4, 5, 6]], order='F')
```

```python
 c.flages  就可以看到排列方式
```

\5. size属性：数组中元素的数量（总个数），是各个维度的乘积

\6. itemsize属性：数组中每一个元素所占用的字节数量，比如int64的话结果是8。

arr_3d.itemsize # int32  是32个bits， -> 4个字节

\7. nbytes属性：数组中所有元素占用的总字节数，这个值一般是size*itemsize

\8. strides属性：元素在各个维度上移动所需要跨越的字节数

```python
d = np.array([[[2, 3, 2], [2, 2, 2]],
              [[4, 3, 2], [5, 7, 1]]])

d.shape, d.ndim   # 显示形状和维度，结果是一个元组((2, 2, 3), 3)

d.strides # 结果是(24, 12, 4)

24是指我们从三维数组的第0个元素跨越到第1个元素，一共需要跳过24个bytes

 

a = np.random.randn(100, 100) 
#生成随机数是float64，64个bits的浮点数，64bits->8个字节
#100*100的随机数-1——1组成的ndarray
#ndarray本身，也可以作为np.array的参数。生成新的ndarray

b = np.array(a, order='C')

c = np.array(a, order='F')

b.strides, c.strides

结果是((800, 8), (8, 800))


```

![image-20250529231052355](C:\Users\kangw\AppData\Roaming\Typora\typora-user-images\image-20250529231052355.png)

### numpy 的简单运算

```python
arr = np.array([[1.,2.,3.],[4.,5.,6.]])

print(arr)

print(arr * arr)

print(arr - arr)
广播成功：arr      -    np.array([1，2，3])
      [1,2,3],      -        [1,2,3],
      [4,5,6]                [1,2,3]

广播失败的例子：广播成功与否：基于两个n维数组的shape来判断的：标量（单纯一个数）肯定可以广播成功

\# 数组与标量的算术运算标量值传播到数组的各个元素

print(1 / arr)

print(arr ** 2)  #arr里面的每个元素都做平方操作

print(arr * 6)  #每个元素 *6 ->numpy里不是很常见 for循环

这些操作是不会改变数组本身的，他是会形成一个新的数组
 所有运算后，原数组不会改变

\# 大小相同的数组之间的比较会生成布尔值数组 数组：numpy

arr2 = np.array([[0., 4., 1.], [7., 2., 12.]])

print(arr > arr2)   #按位置，每个元素 做 arr的第i行第j列>arr2的第i行第j列  操作后的比较结果  ->布尔值的ndarry

(arr > arr2).dtype   #ndarray里装着的数据的类型 -> dtype('') bool
 

\# 不同大小的数组之间的运算称为广播

print(arr2 > 10)
```

### 视图和副本

```python
a = np.array([1, 2, 3])

d = a.view() 
# 创建a的一个视图，我们可以把view理解为python中的引用，即d = a (但id(a) != id(d), 而是id(a) == id(d.base))

一个视图相当于指向同一个n维数组   

d[0] = 100

a #array([100,   2,   3])

d #array([100,   2,   3])

 #d变了，a也跟着变
```

\

```python
# 使用copy

a = np.array([1, 2, 3])

c = a.copy()

c[0] = 200

a  # array([1, 2, 3])

c  # array([200, 2, 3])

\# np.array, np.zeros, np.xxx操作产生的基本上是副本

 #+，-，*，/，也是产生副本
```

\# 对象不是视图，ndarray的base属性一定是None

```python
引用第一个

d.base # d 是视图（a.view（）），所以d.base不是None

print(a.base) # 是创建出来的，不是视图，所以base属性是None

print（c.base）#是副本，不是视图，所以base属性是None


```

\# 运算，会根据操作符不同，出现创建副本/不创建副本的情况

```python
a = np.array([1,2,3])

c = a

a = a + 1 #因为上一行，a+1生成新的ndarray，在重新赋值给a，所以不影响c

print(c)  # 发现c没有被改，说明a=a+1后，a是新的副本

print(a)
```

 

```python
a = np.array([1,2,3])

c = a

a += 1 #这里看似会和 a= a+1 一样，但是实际上有很大区别，没有生成新的ndarray，直接对a本身指向的ndarray做了修改，所以同时是影响了c

print(c) # 发现c被改了，a+=1，a是视图

print(a)

#ndarray里，+= 和+有很大的区别，+=不会生成新的ndarray，a=a+x会生成新的ndarray

\# 四则运算 + - * /， 幂运算 **以上行为通用

 
```

```python
np.may_share_memory(a, b) 

\# may_share_memory如果结果为False，可以说明a和b的内存地址一定不相同，我们可以说它们之间一定不是视图关系

\# may_share_memory如果结果为True，我们可以说a和b“大概率”上是内存共享的，即它们很有可能是视图关系
 #false：a c 是拷贝关系   一定的
 #true：假如a c 真的不是视图关系，但是我也判定为Ture，这样可以安全提醒开发者，不要去随便改其中的一个ndarray，可能会影响另一个

np.shares_memory(a, b)

\# shares比上面多了s，这个方法得到的结果是一定肯定的。

\# 但是它的运算速度比may_share_memory慢

 

\# 不推荐用base：base返回的是前一个视图对象，和原始数组的切片不。
```

### **索引和切片**

#### **普通的索引和切片**

ndarray的切片是原始数组的视图，数据不会被复制，视图上的任何修改都会直接反映到源数组上。

```python
arr = np.arange(10)
arr_slice = arr[5:8] #[0,1,2,..9][5:8]
arr_slice[1] = 1000
print(arr)
#python list的切片 是生成列表的拷贝
#ndarray的切片是对原数组的一个视图
arr_slice[:] = 64 
print(arr)
 
# 如何得到切片的副本：arr[5:8].copy()
```

 为什么numpy的切片是一个视图，而不是副本？NumPy用来处理大型数组，假如切片产生的是数据副本的话，数据复制来复制去会造成严重的性能和内存问题。

高维数组的索引：

```python
arr2d = np.array([[1,2,3],
                  [4,5,6],
                  [7,8,9]])
print(arr2d[2])#选到了 索引为2的行，降维了1维的数组
# arr2d[2]得到的是1d array，可以递归访问
print(arr2d[2][0])
# 可以通过传入一个逗号隔开索引列表，把索引当成列表来选取各个轴
print(arr2d[0,2])#等同于arr2d[2][0]
# arr2d[轴0的索引，轴1的索引]
 
# 多维数组中，如果省略了后面的索引，则返回对象会是低维度的ndarray，它包含更高维度上的数据
arr3d = np.array([[[1,2,3],
                   [4,5,6]
                  ],
                  [[7,8,9],
                   [10,11,12]]
                 ])
print(arr3d)
print(arr3d[0], arr3d.shape)
# 标量值和数组都可以赋值给arr3d[0]
old_values = arr3d[0].copy() #第一行数据拷贝
arr3d[0] = 42 #也是一种广播，42会广播成arr3d[0]的形状，然后按个赋值
print(arr3d)
arr3d[0] = old_values #一个2*3的ndarray 赋值给另一个2*3的ndarray
print(arr3d)
 
# arr3d[1,0] 也可以访问轴0 索引为1， 轴1 索引为0的那些值
print(arr3d[1,0])
# 等价于 x = arr3d[1], x[0]
```

 高维数组的切片：

```python
arr2d = np.arange(1,10).reshape((3,3))
print(arr2d[:2]) # 切片沿着一个轴向选取元素，arr2d[:2]"选取arr2d的前两行"
# 可以传入多个切片，就像传入多个索引一样
print(arr2d[:2,1:])#取前两行，再取第一列
#第二个轴向，只有一个元素，但他有两个轴向，所以还是2维
    
# 整数索引和切片混合，可以得到低维的切片
lower_dim_slice = arr2d[1,:2]
print(lower_dim_slice.shape)
# 取第三列的前两行
print(arr2d[:2,2])
 
# 注意：冒号本身意味着要选取整个轴，可以做以下操作对高维轴做切片，而不降低数组的维度
print(arr2d[:,:1])
 
# 对切片表达式的赋值操作也会被扩散到整个选区
arr2d[:2,1:] = 0 #0广播成arr2d[:2,1:]的维度
print(arr2d)
```

### 布尔型索引

```python
names = np.array(["Bob", "Joe", "Will", "Bob", "Will", "Joe", "Joe"])

data = np.array([[4,7],[0,2],[-5,6],[0,0],[1,2],[-12,-4],[3,4]])

print(names)

print(data)

\# 假设每个名字都对应data数组中的一行，而我们想要选出对应于名字"Bob"的所有行

\# 比较运算（==）也是向量化的，对names和”Bob"的比较运算将会产生一个布尔型数组

print(names == "Bob")#布尔类型的ndarray
\# 布尔数组可用于数组索引

print(data[names == "Bob"])
#每一行，根据布尔数组的true false 直接筛选了；true位置对应的行，保留下来：false的丢掉

\# 注意：布尔型数组的长度必须和被索引的轴的长度一致。

a_test = np.array([10, 20, 30, 40, 50])
#数量不一样直接报错 这里没有广播
\# 错误：布尔索引数组长度为 3，而 a 的长度是 5

mask_test = np.array([True, False, True])  # 长度不一致

print(a_test[mask_test])  # 将报错

 

\# 还可以将布尔型数组跟切片，整数混合使用

print(data[names == "Bob", 1:])

 

\# 要选取除”Bob“之外的数据，可以用 != 或 ~ 对条件求反

print(names != "Bob")

print(~(names == "Bob"))

print(data[~(names == "Bob")])

 

cond = (names == "Bob")

print(data[~cond])

 

\# 组合多个布尔条件，需要使用布尔算术符&（与） 和 | （或）

mask = (names == "Bob") | (names == "Will")

print(mask)

print(data[mask])

\# 注意：通过布尔型索引选取数组中的数据，是创建了新的数据副本（和索引切片不一样），即使返回了一模一样的数组也是如此。

\# 注意：and 和 or不用于布尔型数组，要用 &（和） |（或）

 

\# 布尔型数组设置值，相当于 用等号右边的值 替换 布尔数组中为True的值

\# 将data中的所有的负值都设置为0：

data[data < 0] = 0  #对所有小于0的数给赋值

print(data)

\# 通过一维数组设置整行 或 整列的值：

data[names != "Joe"] = 7 #两个步骤 第一个选 第二个赋值7

print(data)

 

\# 注意布尔索引会降维：

A = np.array([[1, 2], [3, 4]])

mask = np.array([[True, False], [False, True]])

 

print(A[mask])  # [1 4]  #没有维持住维度
```

###  花式索引

术语：fancy indexing。含义：用整数数组进行索引

```python
arr = np.zeros((8,4))

arr[:] = np.arange(1,9).reshape((8,1))#这里我让每一列 变成1--8

print(arr)

\# 以特定顺序选取行子集，只需传入用于指定顺序的整数列表或ndarray
#整数数组：我可以任意的数组，随便打乱行，选出来
rows =[4,3,0,6]
print(rows)
print(arr[[4,3,0,6]])

\# 负数索引从某尾开始选取行

print(arr[[-3, -5, -7]])

 

\# 复杂的花式索引 （配合连续索引）

print(arr[[1,5,7,2]][:,[0,3,1,2]])

print(arr[[1,,5,7,2],[0,3,1,2]])
#相当于a[1,0],a[5,3],a[7,1],a[2,2]

 

\# 对花式索引赋值，会修改被索引的值

arr[[1,5,7,2],[0,3,1,2]] = 0

print(arr)
```

### 数组转置

```python
# 通用的转置方法：轴对换。swapaxes方法，接收一对轴编号，兑换标记的轴以重排数据

arr = np.array([[0,1,0],[1,2,-2],[6,3,2],[-1,0,-1],[1,0,1]])

print(arr)

print(arr.swapaxes(0,1))
#arr[i,j] = 另一个[j,i]
# swapaxes也是返回源数据的视图，不进行复制

# 一维数组到底是行向量还是一个列的向量在NumPy中是不加区分的。所以我们对一维数组进行转置是没有意义的。
```

```python
a = np.arange(24).reshape(4, 3, 2)

结果是

array([[[ 0,  1],

​        [ 2,  3],

​        [ 4,  5]],

 

​       [[ 6,  7],

​        [ 8,  9],

​        [10, 11]],

 

​       [[12, 13],

​        [14, 15],

​        [16, 17]],

 

​       [[18, 19],

​        [20, 21],

​        [22, 23]]])

 

a.transpose(1,0,2)  # 这个变换等于交换的是之前的4和3，所以新数组实际上是a(3, 4, 2)

# 结果是 

# array([[[ 0,  1],

#        [ 6,  7],

#        [12, 13],

#        [18, 19]],

 

#       [[ 2,  3],

#        [ 8,  9],

#        [14, 15],

#        [20, 21]],

 

#       [[ 4,  5],

#        [10, 11],

#        [16, 17],

#        [22, 23]]])

 

np.transpose(a)  # 相当于a.transpose(2,1,0),所有轴倒过来

# 结果是

# array([[[ 0,  6, 12, 18],

#        [ 2,  8, 14, 20],

#        [ 4, 10, 16, 22]],

 

#       [[ 1,  7, 13, 19],

#       [ 3,  9, 15, 21],

#        [ 5, 11, 17, 23]]])

 
# 如果使用"数组名.T"实际上是一个简略写法，就是对a进行转置
```

### 生成伪随机数

numpy.random模块对Python内置的random模块补充了一些函数，用于从多种概率分布中有效地生成整个样本值数组。

![](C:\Users\kangw\Desktop\学习资料\Pictures\概率概念.png)

方差的意义：反应整个结果的离散程度：结果越分散，方差越大；结果越集中；方差越小



```python
# 随机数，np.random类提供了和随机数相关的函数


# 比如np.random.randn()  返回的是服从标准正态分布的随机数
np.random.randn(2, 3)#2*3 标准正态分布的数字
#标准正态分布：所有结果的平均数是0，方差是1，概率密度是正态分布曲线


# 比如np.random.rand()   返回0-1之间的随机数
np.random.rand()   # 生成0～1之间但是不包含1的随机数
np.random.rand(2, 3)  # 生成2行3列的随机数组，这里面的数都是0～1之间但是不包含1的随机数 uniform distribution 平均分布：取0到1范围内的数 概率都是一样的
# 常见公式：生成x～y之间的随机数 (y - x) * np.random.rand(个数) + x

ndarray可以做除法：随机抽样足够多，他的平均数 一定会接近理论上的平均数


np.random.randint(10) # 生成0～9之间的随机整数
np.random.randint(10, size=(2, 3)) 
np.random.randint(5, 10, size=(2, 3)) 


 

# 种子：相同的种子可以生成相同的随机数，我们看似没有种子的时候默认生成的随机数一般都是以系统时钟等为种子计算出来的。

np.random.seed(33)
np.random.rand()       
np.random.seed(33)
np.random.rand()    # 会得到相同的两次随机数
# 我们之所以指定种子，多半是要进行测试操作。也就是说我们生成随机序列，但是需要反复生成相同的随机序列来观察结果。

 

languages = ['C', 'C#', 'Python', 'C++', 'Java', 'SQL']
np.random.choice(languages, 3)#从一个数组里面随机抽一个出来 3代表的是抽几次
np.random.choice(languages, 30, p=[0.7, 0.1, 0.1, 0.05, 0.02, 0.03])    # p中元素数量要和列表长度相等，元素加起来和必须是1   可以指定概率参数p

 

a = np.arange(10)
np.random.shuffle(a)   # 混洗，注意这里没有返回结果，说明传进来的 ndarray本身被修改了（打乱了 里面的数组顺序）
a

 

\# 同样得到一个标准正态分布的4*4样本数组
samples = np.random.standard_normal(size=(4,4))
print(samples)
相当于 np.random.randn
 注意：正常来说，做浮点数 == 比较要特别小心，0.1+0.2==是flase；做浮点数的==比较 一般比较他们差的绝对值 是不是小于有一个很接近与0的数字

\# 伪随机数： 基于可配置的随机数生成器在确定性的条件下生成的

\# normal分布可以通过配置生成器生成

\# seed参数决定了生成器的初始状态

rng = np.random.default_rng(seed=12345)

data = rng.standard_normal((2,3))
```

###   通用函数（ufunc）

对ndarray中的数据执行元素级运算的函数，可以看作简单函数的快速向量化。接收一个或多个标量值，并生成一个或多个标量值。

```python
# 一元ufunc，简单的元素级转换
#f:x->y   f的参数只有一个：一元
arr = np.arange(10)
print(np.sqrt(arr))#对数组里面数组 做开根号运算 arr*0。5
print(np.exp(arr))# e=2.71....； e**x；对arr里面的每个数字x，做一次e**x的运算，生成一个新numpy数组
   np.abs（np.arange（-10，10）做数组里面所有元素的绝对值

# 二元ufunc，接收两个数组，并返回一个数组作为结果
rng = np.random.default_rng(seed=33)
x = rng.standard_normal(8)
y = rng.standard_normal(8)
print(np.maximum(x,y)) # 计算了x和y中元素级别最大的元素。
#x，y里按个取一个更大的值，生成一个新的数组

# 可以返回多个数组的ufunc（不常见）
arr = rng.standard_normal(7) * 5
# 返回浮点数的整数部分和小数部分
remainder, whole_part = np.modf(arr)
print(remainder)
print(whole_part)

# ufunc可接收一个out可选参数，这样就能对存在的数组直接赋值，而不必新建数组
out = np.zeros_like(arr)
np.add(arr,1)
np.add(arr, 1, out=out)
print(out)

```

NumPy会不断补充新的ufunc，列出常用的ufunc

一元通用函数：

abs，fabs(浮点数的绝对值）, sqrt, square, exp, log, log10, log2, sign（计算各元素的符号，1，0，-1）； ceil，floor，rint（四舍五入到最接近的整数，保留dtype），modf(将数组的小数部分和整数部分以两个独立数组的形式返回）。三角函数相关：cos，cosh，sin，sinh，tan，tanh，arccos，arccosh，arcsin，arcsinh，arctan，arctanh

 

二元通用函数：

add,subtract, multiply,divide, floor_divide,power, maximum, minimum, mod, copysign(第二个数组中的元素值的符号复制给第一个数组中的元素）。

比较相关：greater, greater_equal, less, less_equal, equal, not equal, 返回布尔数组

位运算相关：logical_and, logical_or, logical_xor

### out参数

在 NumPy 中，许多函数都有一个 out 参数，用于将计算结果写入到预分配好的数组中，以提高性能并减少内存分配。以下是常见带有 out 参数的操作类型和函数分类：

为什么使用 out？

​            \1.     避免重复分配内存（比如在循环中）

​            \2.     提高性能（in-place 写入）

​            \3.     节省内存（尤其是大矩阵）

\

```python
# 一元ufunc带out参数

np.sqrt(x, out=result)

np.exp(x, out=result)

np.log(x, out=result)#2**？=8  求"？" log是指数的反向运算   log其中有一个参数可以指定底数 不指定的话 底数就是e
底数**几次方=具体的数字   几次方=log（底数，具体的数字）


np.negative(x, out=result)

np.abs(x, out=result)

np.floor(x, out=result)

 

\# 二元ufunc 带out参数

np.add(a, b, out=result)

np.subtract(a, b, out=result)

np.multiply(a, b, out=result)

np.divide(a, b, out=result)

np.maximum(a, b, out=result)

np.minimum(a, b, out=result)
```

## **Numpy继续**

### 向量化，np.where

用数组表达式代替循环的做法叫向量化。向量化数组运算要比等价的纯Python快非常多。

\

```python
# 在一组网格数据上计算函数 sqrt(x^2+y^2)

\# numpy.meshgrid: 接收两个一维数组，并产生两个二维矩阵，对应于两个数组中所有的(x,y)对

import numpy as np

import time

 

\# 创建点坐标
-5,5,每一步涨0.01  
points = np.arange(-5, 5, 0.01)

xs, ys = np.meshgrid(points, points)
#meshgrid接收两个numpy数组，生成numpy数组
xs 想象成横坐标的取值
xy 想象成纵坐标的取值
总共 1000*1000个坐标点

\ ### 向量化实现 ###
求每个坐标到原点的距离
start_vec = time.time()

z_vec = np.sqrt(xs**2 + ys**2)

end_vec = time.time()

print(f"向量化执行时间: {end_vec - start_vec:.4f} 秒")

 

\### for 循环实现 ###

start_loop = time.time()

z_loop = np.zeros_like(xs)#生成和xs 形状一样的数组，来记录结果

for i in range(xs.shape[0]):

​    for j in range(xs.shape[1]):

​        z_loop[i, j] = np.sqrt(xs[i, j]**2 + ys[i, j]**2)

end_loop = time.time()

print(f"for 循环执行时间: {end_loop - start_loop:.4f} 秒")

\# 可以看出for循环明显慢了很多

 

\### 条件逻辑向量化 ###

\# np.where: 三元表达式x if condition else y的向量化版本

xarr = np.array([1.1,1.2,1.3,1.4,1.5])

yarr = np.array([2.1,2.2,2.3,2.4,2.5])

cond = np.array([True, False, True, True, False])

\# 根据cond中的值选取xarr和yarr的值，当cond中的值为True时，选取xarr的值，否则从yarr中选取

\# 列表推导式：

result= [(x if c else y) for x,y,c in zip(xarr, yarr, cond)]

\# 问题：大数组的处理速度慢；无法应用到其他形状的数组

\# 使用numpy.where

result = np.where(cond, xarr, yarr)
生成numpy的数组，cond是true 取第一个 是false取第二个
 

\# where后的两个参数可以是标量

\# 例子：随机生成的矩阵，希望所有正值替换为1，负值替换为-1

arr = rng.standard_normal((4,4))

print(arr)

print(arr>0)

print(np.where(arr>0,1,-1))
可以想象成1和-1 被广播

 

print(np.where(arr>0,1,arr)) # 仅将正值设为1
也可以
 

\# np.where可以只有一个参数，np.where(condition) 的行为是：

\# 对于一个布尔条件，它返回 满足条件的元素的下标（索引），每个维度一个数组。

arr = np.array([[1, 6, 3],

​                [7, 2, 8],

​                [4, 9, 0]])

np.where(arr > 5)

\# (array([0, 1, 1, 2], dtype=int64), array([1, 0, 2, 1], dtype=int64)) 执行结果，每个维度一个索引数组

 

\#可以用上一步的结果，当成索引（整数数组的索引)

arr[np.where(arr)]

np.where(a!=0)#求的是非零元素的下标
np.nonzero 和上面的相等
#(array([0, 0, 0, 1, 1, 1, 2, 2, 2, 3, 3, 3]), array([0, 1, 2, 0, 1, 2, 0, 1, 2, 0, 1, 2]))
```

### all/any

```python
all和any运算操作

a = np.array([

​       [1, 1, 1],

​       [1, 0, 0],

​       [1, 0, 1]

])

np.all(a)  # all要求整个数组全都 不是0，None，空等等结果才是True，否则结果是False 

a = np.ones((3, 3))   # 生成全1的数组

np.all(a)  # 只有所有元素都非0的时候，结果才是True

np.all(a<2)   # 条件判断，如果数组中所有元素小于2，结果为True

np.all(a==2)  # 条件判断，如果数组中所有元素都是2，结果为True



np.all(a=2)   # 赋值，a就成了2，结果是True
相当于临时变量给a赋值成了2，所有结果是True，但是原来的a不变（运行完这行a不会被改变）
np.all(a=0)   # 赋值，a就成了0，结果是False
同上



np.all(a, axis=0)  # array([ True, False, False])

np.all(a, axis=1)  # array([ True, False, False])
axis=1，实际上是针对所有的行去操作
（是几就消除那个轴）
和之前变形的例子类似，all也可以通过数组直接进行调用，比如

a.all()

a.all(axis=1)

(a<2).all()     # 注意条件的写法，不写成a.all(a<2)

all要求所有元素都满足条件的时候才是True，any只需要任何一个元素满足条件即可

对布尔类型数组：any用于检查数组中是否存在一个或多个True，all检查数组中的所有值是否都是True
all，any：一个数组元素--->一个布尔值
           多个值    ->   一个值  聚合函数
聚合  传了轴向的话，（m，n，k）  axis=0； 聚合函数要消掉 axis=0的值 --> (n,k)
聚合类的函数：如果传了轴向，我先从shape去理解，意味着轴向上的shape发生了消减。再去看具体的数据，是针对那些数据做了聚合，达到了消减效果。
```

### 统计

NumPy统计：关于计算整个数组统计值或关于轴向数据的数学函数。

聚合函数：

sum，mean，std（标准差），max, min, argmax, argmin。既可以作为数组的实例方法调用，也可以当成的numpy模块内的函数。（np.sum)

```python
np.random.seed(12345)

arr = np.random.standard_normal((5,4))

print(arr)

print(arr.mean())

print(np.mean(arr))#对整个数组求和除以这个数组的长度 （计算数组平均值）

print(arr.sum())#对整个数组求和

 \# mean和sum等函数可以接收一个axis可选参数，用于计算该轴向上的统计值，最终结果是一个低一维的数组

print(arr.mean(axis=1))  # 计算行的平均值，mean 沿着 axis=1

print(arr.sum(axis=0))   # 计算列的和，sum 沿着 axis=0

 

\# cumsum（累和）和cumprod（累乘）不聚合，产生一个由中间结果组成的数组
对数组每个元素，我都计算出，之前到现在累加和是多少
arr = np.array([0,1,2,3,4,5,6,7])

print(arr.cumsum()) # 返回同样大小的数组，维度变成1维

\# 指定轴向上根据每个较低维度的切片进行部分聚类

arr = np.array([[0,1,2],[3,4,5],[6,7,8]])
不指定轴的话，可以看成把arr每一项都摊开
print(arr.cumsum(axis=0))

print(arr.cumsum(axis=1))

 

\# max 和 argmax的用法  
arr里最大的数据是什么： arr里面最大数据  对应的下标是什么
arr = np.array([1, 7, 3, 9, 5])

print(np.max(arr))       # 9

print(np.argmax(arr))    # 3 （索引位置 3 上的值是 9）

 

arr2d = np.array([

​    [3, 7, 2],

​    [6, 1, 9]

])

 

\# 整体最大值

print(np.max(arr2d))       # 9

print(np.argmax(arr2d))    # 5 （按扁平化看，索引5是第二行第3列）

 

\# 沿行方向（axis=1）：每一行的最大值

print(np.max(arr2d, axis=1))     # [7 9]

print(np.argmax(arr2d, axis=1))  # [1 2]：第0行最大值在第1列，第1行最大值在第2列

 

\# 沿列方向（axis=0）：每一列的最大值

print(np.max(arr2d, axis=0))     # [6 7 9]

print(np.argmax(arr2d, axis=0))  # [1 0 1]：最大值出现在每列的哪一行

 

\# 最小值：np.min， 最小值的索引:np.argmin
最小的数据；最小的数据对应的下标
\# 同名函数：np.amax

np.amax is np.max #等同于 np.max

np.amin is np.min#等同于 np.min
```

 常用的统计方法：

| 方法          | 说明                                                |
| ------------- | --------------------------------------------------- |
| sum           | 对数组中全部或某轴向的元素求和，零长度的数组的和为0 |
| mean          | 算术平均数，零长度的数组的mean为NaN                 |
| std,var       | 标准差和方差                                        |
| min,max       | 最小值和最大值                                      |
| argmin,argmax | 最小值元素的索引和最大值元素的索引                  |
| cumsum        | 从0开始的元素累计和                                 |
| cumprod       | 从0开始的元素累计积                                 |

![](C:\Users\kangw\Desktop\学习资料\Pictures\方差，标准差.png)

在统计方法中，布尔值会被强制转换为1（True）和0（False）。因此,sum

常用于计算布尔型数组中True的个数

```python
rng = np.random.default_rng(seed=12345)
arr = rng.standard_normal(100)
(arr > 0).sum() # number of positive values
(arr <= 0).sum() # number of non-positive values
```

### 结构化数组

```python
之前讨论的ndarray都是一种同构数据容器：数组里装的是同类型数据（int32, float64, bytes_）, 它所表示的内存块中，各元素占用的字节数相同，字节数根据具体数据类型而定。

有一种机制，可以让数组装不同类型的数据（表格型数据），可以看成C语言的结构体

dtype = [('x', np.float64), ('y', np.int32)]

#自定义两个属性：一个属性是float64，一个是int32：x y

#[(属性名，numpy的数据类型)，（属性名2，numpy的数据类型），........]

sarr = np.array([(1.5, 6), (np.pi, -2)], dtype=dtype)

print(sarr)

\# dtype的理解方式 (field_name（名字）, field_data_type（类型）)

\# 数组的元素成了tuple-like对象，该对象中各个元素可以像字典那样进行访问

print(sarr[0]["x"])

print(sarr[0]['y'])

#取代通过数学索引方式 获取具体的数值，而是以一个有更多信息的 属性名的方式去读取

print（sarr[0,"y"]）

#这里会报错，索引只支持整数 或者布尔型的数组 ，这里"y"  没有加[ ],也不是整数，不是布尔型数组

\# 字段名保存在dtype.names属性中。

print(sarr.dtype.names)



\# dtype定义结构类型

\# S32 长度最长为32字节的字符串

persontype = np.dtype({

​    'names':['name', 'age', 'chinese', 'math', 'english'],

​    'formats':['S32','i', 'i', 'i', 'f']}

)

 \# 指定ndarray时，dtype（data type）指定为dtype

peoples = np.array([("ZhangFei",32,75,100,90),("GuanYu",24,85,96,88.5),

​       ("ZhaoYun",28,85,92,96.5),("HuangZhong",29,65,85,100)],

​    dtype=persontype)

 

\# peoples也像个二维列表，但是第二个维度可以用字段名去指定元素

\# 而不是用数字了
people[0]["name"]#像字典一样 去对行里的数据读取

#取所有人的年龄；语文成绩；数学成绩；英语成绩
ages = peoples[:]['age']  # peoples['age']

chineses = peoples[:]['chinese'] # peoples['chinese']

maths = peoples[:]['math']  # peoples['math']

englishs = peoples[:]['english'] # peoples['english']

```

 为什么用结构化数组：提供将数组内单个数据解释为带有任意类型列的表格型结构

1.ndarray只能存一种类型

2.数据可以不通过索引得到，而是通过自定义的属性名得到

3.带有表头的表格，自定义数据类型的时候，其实就是在自定义表格

### Numpy文件

NumPy中文件的读写

数组代表的数据，数据要存储，存储涉及文件读写

```python
1. 读写文本文件：ndarray 存到txt

a = np.random.randn(3, 4)

np.savetxt('array.txt', a)

加载 文本 -> numpy的ndarray

b = np.loadtxt('array.txt')

 

#文本 -> ndarray             np.loadtxt

#ndarray -> 文本            np.savetxt



np.savetxt('array1.txt', a, delimiter=',') #存储时分隔符是“ ，”

b = np.loadtxt('array1.txt', delimiter=',')#读取时分隔符是“ ，”

np.savetxt('array2.txt', a, delimiter='|', fmt='%.2f') # 保留两位小数保存

 b = np.loadtxt('array2.txt', delimiter='|', usecols=(0, 2, 3))  # 读取0，2和3这三个列，delimiter=','这里要求一个字符，不允许是多个字符的字符串

b = np.loadtxt('array2.txt', delimiter='|', skiprows=(1))  # 跳过第1行



#usecols 跳过列加载

#skiprows 跳过行加载  必须是整数 不能像上面一样添加一个元组



 np.savetxt('array.txt', a, header='begin', footer='end')  # 添加头部 和注脚

np.savetxt('array.txt', a, header='begin---', footer='end---', comments='---') #添加comments，comments会加到头部和尾部

 

保存结构化数组：

 names = [ ('Tom', 18, 175), ('Jerry', 22, 180), ('Ben', 21, 170)]

dtype = [('name', 'S10'), ('age', int), ('height', float)]

people = np.array(names, dtype=dtype)

np.savetxt('people.txt', people, fmt='%5s %5d %.2f')

我指定 按"字符串 整数 小数" 去保存我的数组 到txt里面

a = np.loadtxt('people.txt', dtype=[('name', 'S10'), ('age', 'i8'), ('height', 'f8')])

加载的时候可以按照我自定义的类型去加载，可以写上面有的dtpye

 

假设有文件array.txt（含缺失值）

5.294924188845139268e-01,,,-3.231079305555122072e-02

-3.195194746525072821e-02,1.064804458968384715e+00,6.850373831848691752e-01,-5.650699688402434084e-01

,1.079484335420752839e-01,4.863987896514026521e-01,

genfromtxt适合有缺失值 / 带列名的文本

a = np.genfromtxt('array.txt', delimiter=',') # 结果是

array([[ 0.52949242,         nan,         nan, -0.03231079],

​       [-0.03195195,  1.06480446,  0.68503738, -0.56506997],

​       [        nan,  0.10794843,  0.48639879,         nan]])

#genfromtxt 会把文本里面的缺失值，读成numpy的nan，nan代表缺失值，但是一个浮点数的类型





 \2. NumPy特有格式的文件

np.save: 将numpy数组保存成二进制文件

np.load:  将二进制文件读取成numpy数组

arr = np.arange(10)

np.save("some_array", arr)#自动生成后缀名npy；代表numpy特有的数据存储结构

数组是以未压缩的原始二进制格式保存在 扩展名为.npy的文件中

np.load("some_array.npy") #加载的时候是需要写npy的

 

np.savez:将多个数组保存到一个未压缩文件中，数组以关键字参数的形式传入

np.savez("array_archive.npz", a=arr, b=arr)

加载.npz文件时，你会得到一个类似字典的对象，该对象会对各个数组进行延迟加载

arch = np.load("array_archive.npz")

arch["b"] #当成字典拿到第一个数组，字典的键，savez的时候，指定的关键字

将数据存入已压缩的文件，可以使用np.savez_compressed:

np.savez_compressed("arrays_compressed.npz", a=arr, b=arr)

 #savez，save 配合加载的函数都是load

 

\3. 操纵字节文件（多半和其余语言进行交互，这种文件可以是音频、视频等任何格式的文件）

此处的字节文件是一个二进制的字节流文件。

音频文件转成二进制文件

import wave

wf = wave.open('alert.wav')

data = wf.readframes(wf.getnframes())  # 二进制数据(固定用法)

data1 = np.frombuffer(data)      # 二进制解析成ndarray              # array([], dtype=float64)

data1 = np.frombuffer(data, dtype='int64')    # array([], dtype=int64)


```

### 数组扩充

#### 数组元素添加

```python
#数组元首先回忆一下Python中列表元素的添加

a = [1, 2, 3]

a.append(2)

a.append([4, 5])

a.append((6, 7))

a # [1, 2, 3, 2, [4, 5], (6, 7)]  # 注意添加[4,5]和(6,7)

 

#之后我们看NumPy中元素的添加

b = np.arange(12).reshape(3, 4)

np.append(b, [12, 13, 14, 15])

结果会变成一个一维数组：array([ 0,  1,  2,  3,  4,  5,  6,  7,  8,  9, 10, 11, 12, 13, 14, 15])

#NumPy会先将b 和[12,13,14,15]扁平化成一维，然后再append（追加）

 

b = np.arange(12).reshape(3, 4)

np.append(b, [[12, 13, 14, 15]], axis=0)  # 注意添加的是一个(1，4)的二维数组

结果是

array([[ 0,  1,  2,  3],

​       [ 4,  5,  6,  7],

​       [ 8,  9, 10, 11],

​       [12, 13, 14, 15]])

#b:(3*4)   --->（(3+x)*4）；添加的元素：必须是，x*4的维度

#执行往axis=0的轴添加元素，添加的元素在axis=1的轴的维度要和原数组axis=1的维度保持对齐。

#在添加的维度上进行变化，维度（ndim)一般不变

 

 

 

按列添加：

b = np.arange(12).reshape(3, 4)

d = np.arange(9).reshape(3, 3)

np.append(b, d, axis=1)  

结果是

array([[ 0,  1,  2,  3,  0,  1,  2],

​       [ 4,  5,  6,  7,  3,  4,  5],

​      [ 8,  9, 10, 11,  6,  7,  8]])

np.append(b, [[100], 

​                       [101], 

​                       [102]],  axis=1)

# b 3*4；  添加列： 3*（4+x）；添加的数据  他的形状得保证是3*x；

np.append(b, values) #  变成一维，直接拼接

np.append(b, values, axis=0)#在行方向拼接，需要列数一致, 需要维度数量一致

np.append(b, values, axis=1)#在列方向拼接，需要行数一致，需要维度数量一致
```

#### 数组拼接

```python
拼接只有横向和纵向两种拼接方式：

hstack横向拼接： horizontal即横向进行拼接，实际上是在axis=1的维度上进行拼接

横向拼接只允许axis=1的维度上发生变化，其余维度必须保持一致，比如4维数组(2,5,3,2)只有其中的5可以发生变化，其余维度不允许改变

a = np.arange(12).reshape(2, 2, 3) # 结果是

array([[[ 0,  1,  2],

​        [ 3,  4,  5]],

 

​       [[ 6,  7,  8],

​        [ 9, 10, 11]]])

b = np.arange(6).reshape(2, 1, 3) # 结果是

array([

​         [[0, 1, 2]],

​         [[3, 4, 5]]

​        ])

 

np.hstack((a, b))   # 此处是horizontal即横向进行拼接，实际上是在axis=1的维度上进行拼接，结果是

array([[[ 0,  1,  2],

​        [ 3,  4,  5],

​        [ 0,  1,  2]],

 

​       [[ 6,  7,  8],

​        [ 9, 10, 11],

​        [ 3,  4,  5]]])

 

vstack纵向拼接

v：vertical

纵向拼接只允许axis=0的维度上发生变化，其余维度必须保持一致，比如4维数组(2,5,3,6)只有其中的2可以发生变化，其余维度不允许改变

a = np.arange(24).reshape(4, 3, 2)

array([[[ 0,  1],

​        [ 2,  3],

​        [ 4,  5]],

 

​       [[ 6,  7],

​        [ 8,  9],

​        [10, 11]],

 

​       [[12, 13],

​        [14, 15],

​        [16, 17]],

 

​       [[18, 19],

​        [20, 21],

​        [22, 23]]])

 

b = np.arange(6).reshape(1, 3, 2)

array([

​        [[0, 1],

​        [2, 3],

​        [4, 5]]

   ])

 

 

np.vstack((a, b))  # 此处是vertical即纵向拼接，实际上是在axis=0的维度上进行拼接

array([[[ 0,  1],

​        [ 2,  3],

​        [ 4,  5]],

 

​       [[ 6,  7],

​        [ 8,  9],

​        [10, 11]],

 

​       [[12, 13],

​        [14, 15],

​        [16, 17]],

 

​       [[18, 19],

​        [20, 21],

​        [22, 23]],

 

​       [[ 0,  1],

​        [ 2,  3],

​        [ 4,  5]]])

np.concatenate: 最灵活，明确指定轴向axis的拼接，可以在任意轴进行拼接

a = np.array([[1, 2], [3, 4]])

b = np.array([[5, 6]])

 

np.concatenate((a, b), axis=0)

\# → [[1, 2],

\#    [3, 4],

\#    [5, 6]]

 

a = np.arange(8).reshape(2, 2, 2)

\#[[[0 1]

\#  [2 3]]

\# [[4 5]

\#  [6 7]]]

b = np.ones((2, 2, 1), dtype=int)

\# [

  [[1]

\#  [1]]

\# [[1]

\#  [1]]]

 （2，2，？）被拼接的数组得是左边的形状，才能在axis=2做拼接

\# 在axis=2 上拼接

c = np.concatenate((a,b), axis=2)

print(c)
```

![](C:\Users\kangw\Desktop\学习资料\Pictures\斜杠和星号的作用.png)

#### repeat, tile

对数组内数据进行复制，生成更大的数组工具，主要是repeat和tile这两个函数。repeat会将数组中的各个元素重复一定次数，产生更大的数组：

```python
arr = np.arange(3)

print(arr)    # -> [0,1,2]

print(arr.repeat(3)) # -> 每个元素重复3次[0,0,0,1,1,1,2,2,2]

np.repeat（arr，3）#和上面是一样的用法，在numpy里面可以使用
 
\# 如果传入的是一个整数，则各元素都会重复；

\# 传入的是整数数组，则各元素可以重复不同的次数
print(arr.repeat([2,3,4]))
#arr[0] 重复2次
#arr[1] 重复3次
#arr[2] 重复4次  
传入的整数数组数量必须和数组里面的元素数量一致，不然会报错，无法重复
 

\# 多维数组，让元素沿指定轴重复
arr = np.random.standard_normal((2,2))

print(arr)

print(arr.repeat(2, axis=0))
#沿着轴0重复了两次 （2，2） —>(4,2)  

\# 注意：如果没有传入轴，数组会先被扁平化

\# 在对多维数组进行重复时，也可以传入一个整数数组，对各切片重复不同的次数

print(arr.repeat([2,3], axis=0))
#沿着行重复，而且每一行都重复的不同的次数  （2，2）->(5,2)
#这个就是第一行重复两次，第二行重复三次

print(arr.repeat([2,3], axis=1))
#上面是行重复，这个是列重复，其他不变
```

tile: numpy模块级别的函数，沿指定轴向堆叠数组副本的快捷方法。（"铺瓷砖")

```python
arr.tile #报错 numpy的数组  没有这个函数 tile，这里和repeat有区别

\# 一维的例子：

a = np.arange(3)

np.tile(a, 2)  # array([0, 1, 2, 0, 1, 2])

np.tile(a, (3, 2))

\# array([[0, 1, 2, 0, 1, 2],

\#       [0, 1, 2, 0, 1, 2],

\#       [0, 1, 2, 0, 1, 2]])
#相当于沿着行铺设了三次，沿着列铺设了两次
 

np.tile(a, (2, 2))

\# array([[0, 1, 2, 0, 1, 2],

\#       [0, 1, 2, 0, 1, 2]])

 

\# 二维的例子：

arr = np.random.standard_normal((2,2))

print(arr)

print(np.tile(arr, 2))

\# 第二个参数是 堆叠的数量，铺设默认是横向进行的(如下图)
np.hstack（arr，arr）
[0 1 0 1]
[2 3 2 3] 
 

\# tile的第二个参数可以是表示“铺设”布局的元组；元组第i个元素，表示第i个轴

print(arr)

print(np.tile(arr, (2,1)))
#意思就是在第一个轴铺axis=0设两次，在第二个轴axis=2铺设一次
#（2，2）->(4,2)
print(np.tile(arr, (3,2)))
#意思就是在第一个轴铺axis=0设3次，在第二个轴axis=2铺设2次
#（2，2）->(6,4)
```

#### 广播

https://numpy.org/doc/stable/user/basics.broadcasting.html

不同形状数组之间的运算执行方式，自动扩展维度较小的数组，以适配较大维度的数组。

广播机制：

```python
"""

当对两个数组进行操作时，NumPy 会逐个元素地比较它们的形状 (数组变量.shape)。它从尾部（即最右边）的维度开始，向左移动。当两个维度的形状相等或其中一个为 1 时，这两个维度是兼容的,可以被广播的

 

形状1：(2,3,3)

形状2: (2,1,3)  -> (2,3,3)

形状1和形状2的数组做操作可以被广播，相当于在axis=1这个轴复制了3次

 

\# 形状1：(3,3)

\# 形状2：(2,3)
不可以被广播  形状不兼容
np.maximum（np.array[1,2,3]）,np
.array([-1,6,2])）
#两个数组里 每个元素 取更大的那个；前提是：这两个数组的形状是一样的，或者是可以通过广播来达到形状一样
np.maximum（a1，a2）


如果不满足这些条件，则会抛出 ValueError：操作数无法一起广播 (operands could not be broadcast together) 异常，表示数组的形状不兼容，不可被广播

 

输入数组的维度数不必相同。生成的数组将与维数最多的输入数组具有相同的维数，其中每个维度的大小是输入数组中相应维度的最大大小。注意，缺失的维度被假定为 1。

 

\# 形状1：(3,3)

\# 形状2：  3,  -> (3,3)

\#  一定会生成 形状 (3,3)的数组

"""
```

例子：

图片： 看成是一个二维数组，数组里的每个值可以看成像素

​    一个像素要表示的是颜色，颜色要用三个浮点数表示（R（红色）,G（绿色）,B（蓝色））



 有一个 256x256x3 的 RGB 值数组，并且想要将图像中每种颜色缩放不同的值，则可以将图像乘以一个包含 3 个值的一维数组。根据广播规则排列这些数组尾轴的大小，表明它们是兼容的：

```python
Image  (3d array): 256 x 256 x 3      (256,256,3)

Scale  (1d array):  (1)  (1)   3      (3,)

Result (3d array): 256 x 256 x 3
```

当比较的维度中有一个为 1 时，则使用另一个数组的维度。换句话说，大小为 1 的维度会被拉伸或“复制”以匹配另一个维度。

在以下示例中，A 和 B 数组的长度均为 1，在广播操作期间，这些轴会被扩展至更大的尺寸：

```python
A      (4d array):  8 x 1 x 6 x 1

B      (3d array):  (1) x7 x 1 x 5

Result (4d array):  8 x 7 x 6 x 5
```

 不可广播与newaxis：

```python
arr = np.random.standard_normal((4,3))

\# 想要通过减去行平均值的方式，降低数组中每一行的数值

print(arr.mean(1))

\# arr - arr.mean(1) #原始的arr 减去每一行的平均值

\# 报错：ValueError：operands could not be broadcast together with

\# shapes (4,3) (4,)

 

\# 4,3

\# 4,1

 

\# 根据广播机制，上面的示例要让 行均值从(4,)变为(4,1)

转置这里行不通，因为1维的数组，去转置，他还是原来的样子

print(arr - arr.mean(1).reshape((4,1))  
```

 

\# 三维的情况：

\

```python
# (8,3) 广播成 (8,5,3)需要把(8,3)变为(8,1,3)

\# (8,5)广播成 (8,5,3)需要把(8,5)变为(8,5,1)

\# 普遍问题：为了可以广播，需要专门添加一个长度为1的新轴。

\# 可以reshape，但reshape需要传一个表示新形状的元组，有点麻烦。NumPy数组提供了一种通过索引机制插入轴的特殊语法：np.newaxis属性以及全切片插入新轴

\# np.newaxis 配合 slice

arr = np.zeros((4,4))

arr_3d = arr[:, np.newaxis, :]#前面后面中间都可以插一个新轴

print(arr_3d.shape)

arr_1d = np.random.standard_normal(3)

print(arr_1d[:, np.newaxis])

print(arr_1d[np.newaxis,:])

 

\# 三维数组，希望对轴2减去均值，编写以下代码

arr = np.random.standard_normal((3,4,5))

depth_means = arr.mean(2)

print(depth_means)

print(depth_means.shape)

 

demeaned = arr - depth_means[:,:,np.newaxis]

print(demeaned.mean(2)) # should be all zeroes
```

 算术运算所遵循的广播机制 同样适用于通过数组索引设置数值：

```python
arr = np.zeros((4,3))

arr[:] = 5#这里的切片/索引不是多余的话，不写的话，相当于直接修改变量名；写了的话，是对整个数组里的元素赋值

 
#现在想让数组所有列都等于 col=np.array([1.28, -0.42, 0.44, 1.6])
col = np.array([1.28, -0.42, 0.44, 1.6])

arr[:] = col[:, np.newaxis] # 保证形状可广播

print(arr)
```

### 排序

```python
np.random.seed(12345)

a = np.random.randint(0, 100, size=20)   # 产生0～99之间的随机数，一共产生20个

np.sort(a) # 结果是

array([ 1,  1,  7, 10, 11, 14, 29, 29, 34, 36, 38, 41, 59, 73, 77, 80, 81,

​       82, 91, 98])

a
#np.sort（a）#生成了新的numpy数组，对a本身没有任何修改
#a.sort（）#对a本身做了修改，没有生成新的怒骂朋友数组

类比python列表
#sorted  #生成了新的列表
#列表.sort（） #对列表本身做修改


array([98, 29,  1, 36, 41, 34, 29,  1, 59, 14, 91, 80, 73, 11, 77, 10, 81,

​       82, 38,  7])

 

np.argsort(a)  # 对a进行排序，得到的是下标

array([ 2,  7, 19, 15, 13,  9,  6,  1,  5,  3, 18,  4,  8, 12, 14, 11, 16,

​       17, 10,  0], dtype=int64)

 

a[np.argsort(a)]会得到排序后的a，原理：整数数组索引



sort和argsort中的参数

  kind：用于选择排序的算法：quicksort（默认），mergesort，heapsort
#衡量一个算法的优越性
#运行时间（CPU）   ；   时间复杂度
#占用内存（内存）   ：   空间复杂度
#排序的稳定性
  axis：默认值是-1，从最低维度开始排序。
        也可以随便指定轴来排序，拿到所需要的数组
  order：下面演示了order参数的使用方式，即按照什么属性来进行排序, 针对结构化数组
  
np.random.seed(12345)
a = np.random.randint(0, 100, size=24).reshape((2,3,4))
print(a)

np.sort(a)  # 默认基于最后一个维度排序
np.sort(a, axis=1) # 基于第二个维度排序
np.sort(a, axis=0) # 基于第一个维度排序


names = [('Tom', 18, 175), ('Jerry', 22, 180), ('Ben', 21, 170)]
dtype = [('name', 'S10'), ('age', int), ('height', float)]
people = np.array(names, dtype=dtype)
people # 结果是
[(b'Tom', 18, 175.) (b'Jerry', 22, 180.) (b'Ben', 21, 170.)]

np.sort(people, order='name') # 结果是
[(b'Ben', 21, 170.) (b'Jerry', 22, 180.) (b'Tom', 18, 175.)]
也可以通过np.sort(people, order=['name', 'age'])进行排序，即name相同的时候使用age进行排序

要求反的话
#np.sort(people, order='name')[::-1]


python里面
sorted（[1,2,3]，reverse=True）
[3,2,1]
```

### 数组形状调整的其他方法--resize, flatten, unravel

#### resize vs reshape

```python
a = np.arange(12)

b = np.resize(a, (3, 4))

c = np.reshape(a, (3,4))

c2 = a.reshape((3,4))

\# resize生成的数组和原始数组不共享内存空间, reshape生成的数组是视图，共享内存空间

#np.shares_memaory 检查是否共享内存 True/False
#id（a）==id（c）  这种判断共享内存的方法在numpy是不适用的
print(np.shares_memory(a,b))

print(np.shares_memory(a,c))

print(np.shares_memory(a, c2))

 

\# resize不支持order属性，reshape支持

d = np.reshape(c, (3, 4), order='F')#以列优先，内存地址从低到高放入
#可以把内存看成一个巨大的数组，这个数组通过内存地址取索引
#内存连续：内存地址是连续的；内存地址是以字节为单位；数组里的数据 最小单位：一个字节
 

\# resize前后的元素数量不一致不会出异常：resize前元素数量少，现有元素会依次重复使用，resize前元素数量多会抛弃
#np.resize（a，（15，1）） a的0，1，2 元素会重复使用，补充到15个元素

np.resize(a, (3,3))
np.resize(a, (3,6))



a = np.arange(12)
a.resize((3, 4))   # 此处的参数是一个元组

数组变量.resize()这个调用中包含一个参数refcheck，这个参数的默认值是True

当默认值是True的时候对于数组元素数量不一致的变换会抛出异常，如果为False行为和np.resize是一致的

a = np.arange(12)

b = a   

b.resize((1, 2))  #此处得到下面的错误，因为我们是对a的引用b进行元素数量不一致的resize，所以导致错误出现

\---------------------------------------------------------------------------

ValueError                                Traceback (most recent call last)

Cell In[89], line 1

----> 1 b.resize((1, 2))

 

ValueError: cannot resize an array that references or is referenced

by another array in this way.

Use the np.resize function or refcheck=False

 

但是此时如果加上refcheck=False，则对b进行resize不再报错

a = np.arange(12)

b = a 

b.resize((1, 2), refcheck=False)

a  # 结果是array([[0, 1]])

b  # 结果是array([[0, 1]])

 

总结：

np.reshape是产生了一个新的视图，np.resize产生了一个新的拷贝/副本

数组变量.resize 在对数组变量本身做修改

np.reshape元素数量不一致会异常，np.resize不会产生异常

一般情况下，"np.reshape/resize"以及"数组.reshape/resize"没区别。

但是"数组.resize"在元素数量不一致且存在一个引用的时候可能会异常。
```

####  数组扁平化：flatten，ravel

```python
flatten：假设有数组b是

array([[[0, 1],

​        [2, 3],

​        [4, 5]]])

c = b.flatten() #c的结果是array([0, 1, 2, 3, 4, 5])，b保持不变

#数组变量.flatten（）去调用
#生成了一个新的数组


ravel效率相对于flatten高

a = np.arange(10).reshape(2, 5)

a.ravel(order='C')  # 在最低维度的坐标轴方向上对元素进行读取，拉平   默认是"C"

a.ravel(order='F')  # 与 C相反，在最高维度的坐标轴方向上对元素进行读取，拉平：array([0, 5, 1, 6, 2, 7, 3, 8, 4, 9])

a.ravel(order='A')  # FORTRAN语言的结果存放数组时，A会以Fortran的结果显示，否则与C没有区别

c = np.array([[1, 2, 3], [4, 5, 6]], order='F')

c.ravel(order='A') #  FORTRAN语言的结果存放数组, A以Fortran的结果显示

 

a.ravel(order='K')  # 以内存中数组存放的顺序进行拉平

a.T.ravel(order='K')

ravel产生的是视图, 但如果展开的元素之间内存不连续，ravel可能生成拷贝；flatten产生的是拷贝
```

## Numpy数学

### 线性代数

### 介绍

```python
列向量，行向量

[1

 2       [1,2,3]

 3

]

在3维空间内的向量
```

 

应用：数据表示  ——> 房价预测（直接normal equation / 用numpy的最小二乘法）

线性代数和几何的联系：SVD图片压缩

 ![](C:\Users\kangw\Desktop\学习资料\Pictures\矩阵看图像.png)

### 向量

\

```python
# 2d 向量

v2 = [ 3, -2 ]

 

\# 3d 向量

v3 = [ 4, -3, 2 ]

 

\# 向量加法和减法

v1 = np.array([ 3, -1 ])

v2 = np.array([ 2,  4 ])

 

v3 = v1 + v2

 

 

 

\# 向量乘一个数字

v1 = np.array([ 3, -1 ])

l  = 2.3

v1m = v1*l # scalar-modulated

 

\# 向量和向量的乘法：点乘（dot product)

\# 点乘： 点在同一个维度的空间内的向量  -> 数（实数）

v1 = np.array([ 1, 2, 3, 4, 5, 6 ])

v2 = np.array([ 0, -4, 0, -3, 6, 5 ])

 

\# method 1

dp1 = sum( np.multiply(v1,v2) )

 

\# method 2

dp2 = np.dot( v1,v2 )

 

\# method 3

dp3 = np.matmul( v1,v2 )

 

\# method 4

dp4 = 0  # initialize

 

\# loop over elements

for i in range(len(v1)):

 

​    \# multiply corresponding element and sum

​    dp4 = dp4 + v1[i]*v2[i]

 

print(dp1,dp2,dp3,dp4)

 

\# 点乘的性质：结合律和分配律

\## 分配律

n = 10

a = np.random.randn(n)

b = np.random.randn(n)

c = np.random.randn(n)

 

\# the two results

res1 = np.dot( a , (b+c) )

res2 = np.dot(a,b) + np.dot(a,c)

 

\# compare them

print([ res1,res2 ])

 

 

\## 结合律

\# the two results

res1 = np.dot( a , np.dot(b,c) )

res2 = np.dot( np.dot(a,b) , c )

 

\# compare them

print(res1)

print(res2)
```

### 矩阵

矩阵：行和列的数量不一定一样，形状(m,n)

方形矩阵：行和列的数量一样，形状(n,n)

单位矩阵：np.eye(3); np.identity(3)

对角矩阵：np.diag([1,2,3,5,2])

矩阵加法和减法：就是numpy n维数组的加减法

矩阵乘一个数：看成每个元素乘了这个数

矩阵转置：数组变量.T / np.transpose(数组变量）

   转置的转置是原矩阵； A+B的转置是A的转置+B的转置

   对称矩阵：A.T @A  A[ i] [j] =A [J] [i]   以对角线对称    

​     如果是对称矩阵    则  A == A.T

   通过方形矩阵构造对称矩阵：A+A.T

矩阵的迹（trace): 矩阵对角线元素的和

```python
M = np.round(6 * np.random.randn(4,5))

print(M)

\# 提取对角线的值

d = np.diag(M)

 

\# diag函数的另一种使用方式： 向量 --> 矩阵

D = np.diag(d)

print(d)

print(D)

 

\# 迹：对角线元素的和

tr = np.trace(M)

tr2 = np.sum(np.diag(M))

print(tr,tr2,tr==tr2)
```

### 矩阵乘法

#### 定义

不把矩阵看成单独的数字，把它看成一组列向量 / 一组行向量

![](C:\Users\kangw\Desktop\学习资料\Pictures\矩阵的行和列.png)

两个矩阵的乘法：A形状：(m,n)， B形状：(n,p)

A和B的矩阵乘法 会得到一个新的矩阵，让C=AB；

 

C[i,j] = A的第i行的行向量 与 B的第j列的列向量 的 点乘

--> AB能做矩阵乘法的前提：A的行向量 维数 与 B的列向量 维数匹配, 不匹配做不了矩阵乘法；   AB可以做矩阵乘法，不代表BA可以做矩阵乘法

A：(m,n)  B：(n,p)   AB,A的列数 一定B的行数

B：(n,p )   A: (m,n)  p不一定等于m，B的行向量的维数 不一定等于 A的列向量的维数	

 

C[i,j] = A的第i行的行向量 与 B的第j列的列向量 的 点乘

--> C有多少行取决于A有多少行，C有多少列取决于B有多少列，C形状：(m,p)

上述只是矩阵乘法的定义，有其他方便的方式看待矩阵乘法

```python
# np.matmul(A,B)

\#  A @ B  区别于 A*B

\#  上面是numpy里A和B做矩阵乘法的两种写法

\#[[1,3]   *  [[2,3]    = [11 12]

\#[[2,4]]      [3,3]]     [  16 18]

 

 

m = 4

n = 3

k = 6

 

A = np.random.randn(m,n)

B = np.random.randn(n,k)

C = np.random.randn(m,k)

 

 

\# np.matmul(A,B): 矩阵乘法AB

\#   m*n ， x，y  ： n==x

 

np.matmul(A,B)  # 4，3； 3，6 -》 4*6

\# np.matmul(A,A)  # 4，3； 4，3 

np.matmul(A.T,C) # 3，4； 4，6 -》3*6

np.matmul(B,B.T)  # 6*3； 3*6  -> 6*6

\# np.matmul(B.T, B) # 

np.matmul(np.matrix.transpose(B),B)

\# np.matmul(B,C)

\# np.matmul(C,B)

\# np.matmul(C.T,B)

\# np.matmul(C,B.T)

 

\# 矩阵乘法的简单写法：

A @ B

 

\# A * B 不是矩阵乘法，是相同位置的数据之间两两相乘 （哈达玛积）给定行列式的值，计算矩阵内的值：

```

#### 向量-向量

矩阵乘法的定义基于点乘，点乘可以看成特殊的矩阵乘法：

A：（1，n);  B: (n,1); AB -> 1*1 -> 1个数字

 

外积，也是矩阵乘法：

A：（m, 1);  B: (1, n);  AB -> m*n

![img](data:image/png;base64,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)

外积的妙用：AB里，B全是1的话，相当于在重复A的列向量

![img](data:image/png;base64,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)



x @ ones

np.outer  外积

np.matmul 

#### 矩阵-向量

矩阵：A：（m,n)

向量：x：（n,) / (n,1)

生成 （m,) /（m，1）的数组

把A看成一堆行向量，Ax可以写成：

![img](data:image/png;base64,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)

Ax的第i个元素，是A的第i个行向量与x的点乘

 

==不同的乘法看待方式，一定会和基于定义产生的结果一样==

不同的方式，可以让我们有几何上的联想



可以把A看成一堆列向量，Ax可以写成：

![img](data:image/png;base64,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)

Ax的结果是A的列向量的线性组合。组合的系数是向量x里面的值。

 

之前的例子是矩阵乘一个列向量，现在看行向量乘一个矩阵

向量：x.T: (m,) / ()

矩阵：A: (m,n)

生成(n，）/ (n,1)的数组

![img](data:image/png;base64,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)

np.matmul(x.T, A)的第i个元素，是x 与 A的第i个列向量的点乘

也可以把A看成一堆行向量, np.matmul(x.T,A) 可以写成：

![img](data:image/png;base64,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)

 

#### 矩阵-矩阵

四种方式看待矩阵乘法：

​            1.     原始定义

![img](data:image/png;base64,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)

​            2.     外积

![img](data:image/png;base64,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)

![](C:\Users\kangw\Desktop\学习资料\Pictures\外积例子.png)

AB是  for i = 1 到 n， A的第i列的列向量 以及 B的第i行的行向量的外积的 和。 



A的列向量  和B的 行向量 做外积 ，外积的结果是一个矩阵

result += A[:,i]@B[i] 

#result += A[:,i] [ :,np.newaxis]@B[i] [np.newaxis,:]新加轴变成矩阵

注意 我现在A[:,i]和B[i]都是向量，一维的数组

两个向量  做@ 矩阵乘法  是两个向量点乘的结果（内积）最后是个数字 ，不是矩阵  



A：m*n  B：n*p  , m,n,p自己定

np.matmul(A,B)   ==   for i = 1 到 n A的第i列的列向量 以及 B的第i行的行向量的外积的 和。 

 

 

​            3.     列向量的组合

![img](data:image/png;base64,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)

​            4.     行向量的组合

![img](data:image/png;base64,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)

![](C:\Users\kangw\Desktop\学习资料\Pictures\矩阵乘法看成行向量.png)

对矩阵乘法有这么多看待方式似乎有些过度，尤其在有原始定义的情况下。这些不同看待方式的优势在于，它们允许在向量的级别上进行运算，而不是在数字上。为了充分理解线性代数而不迷失于复杂的数字运算，关键在于尽可能运用广泛的概念

==矩阵乘法的结合律==

==矩阵乘法的分配律==

```python
import numpy as np

 

np.random.seed(42)  # 保证每次运行结果一样

 

\# 生成3个3x3的随机矩阵

A = np.random.randint(0, 10, (3, 3))

B = np.random.randint(0, 10, (3, 3))

C = np.random.randint(0, 10, (3, 3))

 

print("A =\n", A)

print("B =\n", B)

print("C =\n", C)

 

\# 分配律：A @ (B + C) == A @ B + A @ C

left_distribute = A @ (B + C)

right_distribute = A @ B + A @ C

 

print("\n分配律验证:")

print("A @ (B + C) =\n", left_distribute)

print("A @ B + A @ C =\n", right_distribute)

print("分配律是否成立？", np.allclose(left_distribute, right_distribute))

#np.allclose(numpy数组1,numpy数组2)1，2里面的元素按个看，是不是全部都是接近的，返回一个布尔值
 

\# 结合律：(A @ B) @ C == A @ (B @ C)

left_associative = (A @ B) @ C

right_associative = A @ (B @ C)

 

print("\n结合律验证:")

print("(A @ B) @ C =\n", left_associative)

print("A @ (B @ C) =\n", right_associative)

print("结合律是否成立？", np.allclose(left_associative, right_associative))
```

==矩阵乘法不满足交换律:  AB ≠ BA==

3 * 4  4 * 5  直接不能做乘法

即使两个矩阵，能够交换做乘法顺序，也不一定相等



==矩阵的迹（trace）与矩阵乘法   trace(AB) == trace(BA)==

trace：矩阵的对角线的和  

```python
A = np.random.randint(0, 10, (4, 4))

B = np.random.randint(0, 10, (4, 4))

 

print(f"A =\n{A}")

print(f"B =\n{B}")

 

AB = A @ B

BA = B @ A

 

tr_AB = np.trace(AB)

tr_BA = np.trace(BA)

 

print(f"\ntr(AB) = {tr_AB}")

print(f"tr(BA) = {tr_BA}")

print(f"tr(AB) == tr(BA)? {np.isclose(tr_AB, tr_BA)})"
```

#（A@B）的转置 == B的转置@A的转置

np.matmul(A.T, A) 一定是对称矩阵.  np.matmul(A.T,A).T 等于 np.matmul(A.T, A.T.T) 等于 np.matmul(A.T, A)

 

回看单位矩阵：np.eye/np.identity，对角线全是1，剩下地方全是0的方形矩阵，可以从四种看待矩阵乘法的方式去理解 单位矩阵在矩阵的乘法的角色，和1在实数乘法的角色一模一样，np.matmul(单位矩阵, 任何矩阵)，np.matmul(任何矩阵, 单位矩阵)的结果都是任何矩阵它自己。

![](C:\Users\kangw\Desktop\学习资料\Pictures\单位矩阵的用法.png)

### 秩，空间，线性方程组

1.空间的概念

在线性代数中，考虑矩阵中的列向量，它们通过乘上系数，和其他乘上系数的向量做加法，这个系数可以是任意实数，最终所有组合出来的向量，张成（span）一个列空间，也叫一个子空间。

```python
import numpy as np

 

A = np.array([[1, 2],

​             [2, 4],

​             [3, 6]])

​                 

\# 查看列空间的维数（秩）

np.linalg.matrix_rank(A)  # 输出为 1

\# 解释：A 的列是线性相关的，它们只能张成一个一维空间（直线）。
```

矩阵的秩 等于 矩阵内所有列向量能张成的列空间的维度数量.

关注的是A的行向量生成的空间，行空间：c*[1,2 ] c 是任意实数，所有向量的集合

这个行空间的维度是一条直线，所以是1维的，1== np.linalg.matrix_rank(A)

np.linalg.matrix_rank(A)   =np.linalg.matrix_rank(A.T)



2. 线性相关与线性无关

定义：

一组向量线性相关：存在非全为零的系数，使得它们的线性组合为零。

一组向量线性无关：只有系数全为零时，线性组合才为零。



几何：只要一个向量 会在其他向量生成空间内，那这些向量就是线性相关的

反之，如果每个向量 都互相不在对方生成的空间内，所有向量构成的空间都贡献一个维度，那么它们线性无关的

![](C:\Users\kangw\Desktop\学习资料\Pictures\线性相关零空间.png)

```python
v1 = np.array([1, 2, 3])
v2 = np.array([2, 4, 6])
v3 = np.array([1, 0, 1])

# 构造成一个矩阵，每列是一个向量
V = np.array([v1, v2, v3]).T
np.linalg.matrix_rank(V)  # 输出为 2，说明有两个线性无关向量


# 解释：A 的列是线性相关的，它们只能张成一个一维空间（直线）。

#   [2,4,6] = 2*[1,2,3]
# 一组向量  线性相关：存在非全为零的系数，使得它们的线性组合为零向量。
# [1,2,3] [2,4,6]     c1=2, c2=-1;    2*[1,2,3] + (-1) * [2,4,6]  = [0,0,0]  -> [1,2,3],[2,4,6] 是线性相关的

#  [1,2,3], [1,0,0], [2,2,3]
#   三个向量 线性相关：  c1=1， c2=1， c3=-1；  1*[1,2,3] + 1*[1,0,0] + (-1)*[2,2,3] = [0,0,0]   [1,2,3], [1,0,0], [2,2,3]是线性相关的

# 一组向量线性无关：只有系数全为零时，线性组合为零向量。
#  单位矩阵里的列向量：[1,0,0], [0,1,0], [0,0,1]  这三个向量是线性无关的

#   看矩阵的秩，来判断线性相关 和 线性无关


#   如果三个向量 v1 v2 v3是线性相关的 意味着存在c1 c2，c3 不全是0
#                   c1*v1 + c2 * v2 + c3 * v3 会是0向量
#                    c1*v1 + c2 * v2 = -c3 * v3

#                     v1 v2 可以组合出v3向量，意味着v3可以不参与列空间的生成
#

v1 = np.array([1, 2, 3])
v2 = np.array([2, 4, 6])
v3 = np.array([1, 0, 1])

# 构造成一个矩阵，每列是一个向量
V = np.array([v1,
              v2,
              v3]).T


np.linalg.matrix_rank(V)  # 意味着v1，v2，v3是线性相关的， 它们可以生成2个维度的列空间， 这三个里面有2个向量是线性无关的
```

3. 秩的概念

定义：一个矩阵的秩是其列向量中线性无关向量的最大数目。

定理: 矩阵的秩 和 矩阵的转置的秩是一样的, 所以一个矩阵的秩也能是其 行向量中 线性无关向量的最大数目.

 rank是一个数，这个数可以反映  最多有多少个列向量 是线性无关的

有多少个线性无关的向量,就表示这些向量能张成(span) 多少维度的空间

秩 = 列空间的维数 = 行空间的维数

 

矩阵的列秩是构成 A 线性无关集的最大列子集的大小。列秩通常被简称为 A 中线性无关列的数量。同样，行秩是构成 A 线性无关集的最大行数。

对于任何矩阵 A ，A 的列秩等于 A 的行秩(rank(A) = rank(A.T)，因此这两个量统称为 A 的秩，记为 rank(A)。

```python
 \# rank(A) == rank(A.T)

\#  A.T之后，原来A的行向量，变成了A.T的列向量

\# A.T的rank 体现的就是 A的行向量能生成的空间的维度
```

4.秩的求法

秩可以通过以下方式求得：

  观察线性无关的列数或行数

  使用`numpy.linalg.matrix_rank`函数

 

5. 鸡兔同笼问题与线性方程组

问题：有若干鸡和兔，共有头35个，脚94只，求鸡和兔各几只？

建立方程组：

 

1*x + 1*y = 35  （x为鸡数，y为兔数）

2x + 4y = 94  (鸡2个脚，兔有4个脚）

 

二元一次的方程组，可以转成矩阵乘法的形式

[1 1      *   [x      =  [35

 2 4]         y]          94]

A           x( 未知数向量 ）  = b

Ax = b   n元一次方程组的通用形式，n取决于A的形状（n*n)

x * [1 2] + y * [1,4] = [35, 94]

 

转为矩阵形式：

```python
A = np.array([[1, 1],
                 [2, 4]])
b = np.array([35, 94])
 
# 解方程组
# x = np.linalg.solve(A, b)
# 消元：[A, b]   第二行 -= 2*第一行; 
# 第二行 /= 2; 
#   [1 1  35 
#    2 4  94]
#     [1 1 35
#     [0 1 12]
#         y =12
 
#    [1 1    *[ x      直接看第二行 0*x + 1* y = 12 y =12
#     0  1]      １２]    
 
 
# 第一行 -= 第二行
print(x)  # 输出 [23. 12]，表示鸡23只，兔12只
 
# 没有解 或者有无穷多个解 np.linalg.solve会报错


#解方程  Ax=B  np.里那两个。solve（A，b）  直接解出x
x=np.linalg.solve（A，b）


```

6.消元法求秩

通过初等行变换(消元法)，把矩阵化为阶梯形（行简化阶梯形），从而数出非零行数，即为秩。

#消元后的矩阵，有多少个  不是全0 的行  ，就代表我的秩是多少

秩影响线性方程组的解的情况。

转化成阶梯形的过程，可以类比在手动解二元一次方程组，只不过步骤更加程序化，从而能编写代码去解决N元一次方程组的问题，

np.linalg.solve(A, b)

 

\7. 实际计算中如何找秩

在实际工程问题中，我们常使用数值方法计算秩。`numpy.linalg.matrix_rank`是最常用的工具，它基于奇异值分解（SVD），非常稳定。



```
A = np.random.rand(5, 4)
A[:, 3] = A[:, 0] + A[:, 1]  # 构造出第4列是前两列的和
np.linalg.matrix_rank(A)  # 输出应为 3
 
```





总结：

  秩是衡量矩阵中 行/列向量 线性独立的指标

  通过线性无关性、子空间维度等角度都可以理解秩

  numpy内部实现，通过奇异值分解 计算秩

  在n元一次方程组，如鸡兔同笼中，秩决定了 方程组的解的唯一性（秩=n）秩<n ; 方程组要么无解，要么有无穷多个解

 

除了np.hstack, 更方便的把一堆向量，按列的组装到一起

```python
# 组装列向量

v1 = np.array([1, 2, 3])

v2 = np.array([4, 5, 6])

np.hstack((v1[:, np.newaxis], v2[:, np.newaxis]))
#hatack  参数是一个元组或者列表
#hatack 至少要有两个轴，才能让我按预期横向拼接
 

\# 更方便的方式, 不用把v1 v2插入新轴，还是一维的样子，直接横向连接
np.column_stack((v1, v2))

 

\# 组装行向量, 还是直接vstack

np.vstack((v1,v2))
```

随堂练习：怎么用numpy判断一个向量 在不在 其他向量生成的子空间内？

提示：和秩有关，联想秩的定义（线性无关）

![](C:\Users\kangw\Desktop\学习资料\Pictures\判断向量在不在一个平面内.png)



秩的数学性质：

对于 形状(m,n)的矩阵A, 形状(n, p)的矩阵B

​            \1.     rank(A) ≤ min(m, n)。如果 rank(A) = min(m, n)，则称       A 为满秩的。

​            \2.     rank(A) = rank(A.T)。

​            \3.     rank(np.matmul(A,B)) ≤ min(rank(A),rank(B))。

​            \4.     rank(A + B) ≤ rank(A) + rank(B)。

### 行列式

==np.linalg.det（）==

输入一个矩阵，    输出一个数

==不是方形矩阵，没有行列式！==  报错

矩阵A的行列式，数学符号：det(A);  或者 ![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHcAAAA3CAIAAAC5A0KxAAAFZUlEQVR4Ae2cf2wTZRjHz4UsBEESiEAU/sA4ldGoDSHBhMTEmMzwB465RacRxDHBIYrY4YZKExnFWX9sixi3AckYI1uXmXUgdgEntH9ANtnSbbK5CBNJxZKsy7qsaZpLzrTr3d6+PL3ee7e9d67v/bN7nrzv+33ez/v27p72uXECO+aeABeXCPV3OHuDc6+XRgoI0jhl/kbZ8ox93WEIwtRPpZvWZ0vH+g372yehdunh4/85845ZgpGdbXrR+msImjqKVKQ8cHApt/caSDnYXLhg7Rvfnm2JH61X/oxAw6aJb2roF4eIosmWu2Ll7nNT0NR5BKkyyplmaw+4AtDwaeQLdR3IWsUoz/GKM8pzDDg2PKPMKNMgQEOD7eV0oDzubauyV31fY7fVnB/4zVHr/J3mMwotdT33Mu+7eGRrzocdt6OP1ZPd1a888dCaPU5aiSVNdf0oR27Ubltt+sA1Fv/IBtt3P7ok74SPp/ERFuiqk1K+vnMx9+pl8FMdbC4kyErGzpVkZZgPecSsM3zNunHR85VeKV3kA6N9bmetZUvOYbfYSACdKpZFpbrPc/rrL7+yH/ukpNjyg1v5hpCljCAVc7+eNxc/kH9JO+XAj7se4Z4uuyImnZGRmpxFT310UbQFYaLP2eDobCrJWrPXJXlBJzllVer8ndbPbS5/TC3QVbbxsYL6IWlPyMcgSxlBKlJGkm58YJK9HO61bc5YWdQ2Lg7ib3x92aqdjoAg8DxyzQh5Sp9EKceag05xICV/1alPXbKYlufV3Y6FN3lhX9bS/JN3lcgJgixlBOlsU+45smnhcxXSlx6BjnfXLsmt+5uPDNVXt9yTYgeBgk6pi4KTsDr1yL9DA6PTN2fed7Lg4XUHOhV+6agTZWGic7/JXD59weX97m+2PZ75TLk7FPnjhL1hdGYzg0BBpwK4M020qEdHGfdYX9hQ1DSi8IKh114WBH603VLwtr31vKPObm+82n+2eHNexenjFd91zexkQQCBgs4ZhErONKgL4eEze7YWn/ISPHLqtZdjKCKBW96+YX/8CSLsHxn2Sfe5aVYgUNCphG1iG1Xq/B3X0fePXvgrIggT3p5+haR1pZw4a8gKuaG7H+SEemv14er83a6qjyvbvTdv3RwZ7G46XPmzwa/LqQGEB9rs1tLXzJmcKd9iPdbSG318BJ2pxyJvAQiFvcdfXr2Ak44HX6oeVnhhNvheJsdjyB6MMo1lYZSNSBlJuvHwSHI/vO88t2X3MoJUzP2QpBsnwyjjRCRbljKCVKSMJN3SGPETRhknItmylBGkjLKETMUJo6wCGnEXRpkYmYoOjLIKaMRdGGViZCo6MMoqoBF30ZsyrYoIGAwtdT0p06yIuJ8yTXX9KNOtiMAp01UnpYwk3XjgZLlf6ooIqPiBXj0GqA45cQyQLUsZQSrmfkjSjQ9HRDlVRUSS4gdK9RigOujEIcC2LGUEqUgZSbrxAUkop6yIkCt+0Py7nzp1uZBwFpgtSxlBOtuUU1ZEyBQ/aKesTl0mJIwqbupEWWk9RjTc+4ofNFPWpA6GhGPFbL0oK6zHAIsftFPWog6GhFHFTd0oRwNJVRGRpPhhFiirVk8SEo4Vs3WljMWSaCYvfsDLJBL7zY4FqoNOJXpGpZyk+AEok1AyS9I2oDroVDayUSkri/7/0opRprFSjLIRKQ8eXMa9B//nhmBzIbfw2dztO6aPt3ZVXZbeB6ExFYNp3HN9URRHsWP7lnXcimRvuyNI47mfELzacMojvtaUOK/w9UZrOXJ81gCvRmKveWuNeeo/RWgcsjkG4dpFBKlIed5CMcTEGGUay8AoM8o0CNDQ+A+AktzTLDydZQAAAABJRU5ErkJggg==) （也可以是 |A|）

==只有方形矩阵有行列式，它最终得到的是一个数字==，这个数字需要整个矩阵里的数字参与计算。   

计算公式复杂，但是计算的结果有几何意义，并且和其他矩阵的概念关联：

![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAj0AAACpCAIAAABPmxsqAAAgAElEQVR4Ae2dfXBU5b3HtwzDMCAwhbE6KncGWxSRCzf1poXWe9trVTq2lzfhInT6YhEFLL5GBV/AgQCFhUoQsYSgN0GsgcGboMUgNFcTFSRICCABWkVgUppMSRqY5GZ2dua5c/Ytu3t+z8s559nzknz3n+w+53l+v9/z+Z2cLxvOfjfE8AABEAABEACB4BAIBadUVAoCIAACIAACDLqFkwAEQAAEQCBIBKBbQeoWagUBEAABEIBu4RwAARAAARAIEgHoVpC6hVpBAARAAASgWzgHQAAEQAAEgkQAuuWzbnVc7sioKNp67lRjY2PjqXOXohkHHL5obzrdePLkycYvmtPzZWd3mATLQQAEQEA/AeiWfqYOIl7+w39e/6v305WkteQnA0dNnDJlxot7Wh0Ezl7adaDoV5N/es+4wWOe/6wredCcPXkEP0EABEDANwSgW75phVFI++s/Cs3cnalbk38YPq31rVb3jtvfmPm9F7p1y5y9eyqegQAIgIBPCEC3fNKIeBlm5WgtgW75qkUoBgRAwGsC0C2vO5CRH7qVgQMvQAAEQMBMALplZuLhCHTLQ/hIDQIgEAwC0C1f9Qm65at2oBgQAAE/EoBu+aorSrrV1rBrfXj9pg3hlRvePX54x+bKz1N3BFrcTFDvy9BHwCIwTAcBEPABAeiWD5rQXYJUt6JN+5ZPmvj47nMRxtiVQ0X33jR4+LzKy90RLD3Tq1stH5euWvai5LFsVdmBS5aKzJqsl0BWcLwEARAIAAHolq+aJNGtyMnNU28Y82hV8sJ/ueKh6wdNK2mye5u8Vt2KnHh11rjRoySP0eNmvXrCEF17D90E7FWBVSAAAl4SgG55Sd+UW6xbl95ZMLJP3rO1nYl1XQeX5g/4weqGuAxEW8/W11RuLrhn4pKa5AxjIm/c+LhY0D6/ZYOAYPsm/BgAARAIAgHolq+6JNSt1rcfuC40dtGHyY8lR85smDhg1JP7Eq/b6ytLd+zdvmDk8IerklOMzfHGA6hbdggItu+r1qMYEAABVQLQLVVSrswT6VbXkZW397lmzq62ZCXN22YPvfb+Ha2MRaPJvxR21j51c5ZuxabT41rfb0Xqw3cO6RuSPPoOuXvdUZt/J7RPgN5+EiR+ggAIBIoAdMtX7RLqVt3y8f0nFNYlbx5s3T1/xKApxeejkcYtReUt8X3wLtD0uFbdYm1HK4o3bZQ8Nm2uONpuk3mXbQL09m2WgWUgAALeEoBuecs/K7tIt1j73sfG5C2O/99VtLnmd1O/1W/c4prOyOmScOnZxBsu3gWaHterW1l7ycFL2wTo7eegQoQEARDIPQHoVu4ZW8gg1C0WPVtRMOPX4Z3v7igOh7cdOPbm3NunFZa9UrixOvFuizHeBZoeD5pu2SZAb99CYzAVBEDAPwSgW/7phZIffKT1y4b6U82JGwa7ms+cakq/CYN3gabHA6dbRrPsEKC376vWoxgQAAFVAtAtVVKuzBO/31IoobOGc18GOR5I3ZJQIAmQg5JAOAwCIOBTAtAtXzXGiW51Hd8VXvrUfXn9QmOmFyxdVX4kcQMHbzyA98FLekXulByUBMJhEAABPxOAbvmqO050y8ZGeuL7LRsYsAQEQCBQBKBbvmrX5Z0zRj1Une520Vryk9B1t33/+3cUvP13jaV21KycNOG7+f8UuvX57u87NmfXmBGhQAAEQEAPAeiWHo65ixK50t7W1tbWfsXmh3U5lUU62o247Ze7kh9Z5kzEMAiAAAj4iwB0y1/9QDUgAAIgAAJiAtAtMR8cBQEQAAEQ8BcB6Ja/+oFqQAAEQAAExASgW2I+OAoCIAACIOAvAtAtf/UD1YAACIAACIgJBFa3Oo/trjxi9/vpxUx661Eg7a2dx75BIFgEgqpb0ZOLhvVZeCj5nR4Z0Dv++NT4W0enHrfe9ljFlYwJvepF9K9vPJiXgjF69Jg7l/5v+gfEUjBESFOT8AQEQAAEvCYQWN06/vSQ0MMHSd26/NasviN+9tKb5YnHzg//ovezT143zVr+jsY/7Uii2L5yyjeueeiddCfeVLCoAGlqEp6AAAiAgNcEeqhu9ctbmvp+Ra8R+yl/Z/UTI6+FbvmpJagFBEDAKgHollVigZ4P3Qp0+1A8CICAQQC61avOA+hWr2o3NgsCPZMAdKtn9pWzK+gWBwyGQQAEgkMAuhWcXmmoFLqlASJCgAAIeEsAuuUtf5ezQ7dcBo50IAAC+glAtxJM2xp2rQ+v37QhvHLDu8cP79hc+Tl5j73+DsQiupUdupWjBiIsCICAewSgW4yxaNO+5ZMmPr77nPExryuHiu69afDweZVumXG4mR265d6vFjKBAAjkiAB0i0VObp56w5hHqy4lEF+ueOj6QdNKmtz5PkV3s0O3cvR7hLAgAALuEQisbn12/1WhmR+Qf8u7/NYsC587vvTOgpF98p6tTXofdR1cmj/gB6sbUhYb0daz9TWVmwvumbikJjmJkYM22mYze1Nt2bo1a8Ornlswt+D3NeoSK9QtAVIbO8MSEAABEMgNgcDqVt3Pr/ra9P3Odav17QeuC41d9GHS+ihyZsPEAaOe3Jd8zVh7fWXpjr3bF4wc/nBVapQctN4iW9mjF3YuW1nVHMvWWr0o/8YZWxpTKiuuQahbAqTiqDgKAiAAAi4SCKxuCcz0rLzf6jqy8vY+18zZ1ZZk3rxt9tBr79/Rylg0mvaXws7ap25O163YdHIwGUjlp73sHfsLxgybVnwuVt6VPQtHDpm+9aJKOsaEuiVAqhYds0AABEDABQK9Xrfqlo/vP6EwZWbYunv+iEFTis9HI41bispbUh0gJYocTC1ReNJlL3vkb43Hz8ZvG4k2bZ1x9S1P7FU0vIduKXQFU0AABPxNoLfrFmvf+9iYvMXx/7iKNtf8buq3+o1bXNMZOV0SLj3b/YaLlChy0FK/nWQ3ErXVLr3jtjnbzyj+mRDvtyx1B5NBAAR8SaDX6xaLnq0omPHr8M53dxSHw9sOHHtz7u3TCsteKdxY3f1uizFSoshBa212kJ11nXpj3qS5rzVYuGEf77estQezQQAEfEgAumU0JdL6ZUP9qebE3YJdzWdONaXuwIg3jZQoctB6k21lj16oWvHIij1fRRhrb6g7pqhd0C3r7cEKEAABnxGAbqk1pLOGui+DGlSLZ21Wdvboxer1z6yuaPjiyy/OnDi0fcnq9/D/W9aIYjYIgEBwCUC3pL3rOr4rvPSp+/L6hcZML1i6qvyIcfM9OSgNZWMCkair4ZXJN/QNpR4Df1x0SvE/uPB+y0YLsAQEQMBfBKBb/upHjqvpIbql0c5RYyiNvdNbld5oGreJUCBgjwB0yx63gK7KqW61fFy6atmLkseyVWUHko5atiBqtHPUGMrWVuhFeqvSG42uGKMg4DIB6JbLwL1Nl0vdipx4dda40aMkj9HjZr16QvGvmgQrjXaOGkMRhdod0luV3mh294R1IKCZQGB1S2CmZ8UvQzNOv4cT6pYAqV/2JbZzJE0jyUHGmCQUxwEyyhnPANTx/jNjB6X9B2TqfyK7n/QdlLe4OuueVSOGpCrKKjP2hQa0X6UkGrUXHq6MDeIFCHhLILC6JTDTg25xzymhbgmQcgO6e0Bi50iaRpKDjAlD8RwgeeNZFDo+Ck/JzxsreuTlT137ifltp7AqjlUm41YljMZZxcGVtUO8BAFPCQRWtwRmetAt7ikl1C0BUm7AtAOR+vCdQ8TvMkKhUN8hd687ar5gp8XhP1WycyQ/VGcaFIfiOUDyxvklWzsirioRy7QXXlXiaLxVRhZTCmvbwGwQyDEB6FaOAfsrfC51i7UdrSjetFHy2LS54mi7TShKdo7kNdc0KAnFc4DkjdvcUPYySVXx6aa9ME5VkmicVUYSc4rsSvEaBLwkAN3ykr7ruXOqW7nfjYqdI3nNNQ+qhDI2xHOA5I07g6BSlXkv3Tkzq1KJRu5RlKI7GZ6BgFcEoFtekfckb8B1S8VMkrzmEoMqzpA8B0jeuPOeKlRF7CWe11yVQjTS5ZKbwvkGEQEENBCAbmmAGJwQQdctg7TEzpG85pKDklA8B0jeuLazwM4GGbcqYTTOKg4ubTtEIBBwRgC65YxfwFb3BN2SIM/2coxNJwdFgXgOkLxxUSzNx4i92KuKv4pIoXkTCAcCTghAt5zQC9zanq1bhJejPSdJngMkb9yt84DcILNXFWcVncKtDSIPCCgRgG4lMHnr4eZW9p6tW0pnPCaBAAgEnQB0K2Y3sG/5pImP7z5nfK7oyqGie28aPHxepeJXWjk+A9x0kINuOW4XAoAACHhNALrFvPVwczc7dMvrXzjkBwEQcEwgsLolMNOz5pch9nDjmb/psnGzmZ1yllM5F4S6JUCqEhtzQAAEQMAVAoHVLYGZniXdEnq4Gap1YeeylVXNsWa0Vi/Kv3HGlsYIzynOcstsZeeUpJJcqFsCpCqxMQcEQAAEXCEQWN0SmOlZ0S2xhxtjLKc2bvayi0qSnDRC3RIglYTFYRAAARBwj0Cv16265eP7Tyis60ogb909f8SgKcXno5HGLUXlLcbHXP/WePxs/B6NaNPWGVff8sTeK4nJjj+eKXGQ42UXlCQ5c6BbEkA4DAIg4H8CvV23mKqHG2VV51i3HGU3Tq5MPzr56QbdkjPCDBAAAZ8T6PW6pWJ5Z/TQbP6mxTZbxUGOk50sSXK6QbckgHAYBEDA/wSgW0aPhB5usZszqlY8smLPV8YNGQ11x5Kf7HL+fit2gtjKznGWk5xx0C0JIBwGARDwPwHolrRH3tq4kdnJQelGjC9Wqn5i5LUPvUN8QTxjUdyXoYIQc0AABLwmAN2SdMBbGzcyOzko2UbiMHRLjRNmgQAI+JgAdMvHzdFfGnRLP1NEBAEQcJkAdMtl4N6mg255yx/ZQQAENBCAbmmAGJwQ0K3g9AqVggAIcAgEVrdOPD009JtDyY8LZ+zu8luzQv3/Zcovfhl//OqB9R90ZkzoXS9aqn47J4Hil7+455bQN3j3ZQiQ9i5i2C0IgICvCQRVt9jlA6Wv1V4i2XZ9tm3p4rTHC6W0vpGLe97gpdotz6fReHbljhPG97WYHwKk5skYAQEQAAGPCARWtzzihbQgAAIgAALeEoBuecsf2UEABEAABKwRgG5Z44XZIAACIAAC3hKAbnnLH9lBAARAAASsEYBuWeOF2SAAAiAAAt4SsKJbncd2Vx5Jesp6Wzay54AA+psDqAgJAiCgnYAF3YqeXDSsz0LOLeXRv5TN+4/bMx//PnnFB6SDq/ZdICBFoOvwhp/98N8yHz/8xSv15IfeGBP2l4qPMRAAARDwgoAV3RL5hUc+X3tHqO+tP50zt/vx4JMlqe8R9mJvvT1n5PM3n5v3YPfjgam3DQl9+/mPOR/Chh98bz9hsH8QCAgBnbrV5+o5u5JfYR+Q7feqMjv+VDC6L3SrV/UcmwWBnkgAutUTu0rvCbpFc8EoCIBAsAhAt4LVLyfVQrec0MNaEAABvxCAbvmlE7mvA7qVe8bIAAIgkHsC0K3cM/ZLBuiWXzqBOkAABJwQgG45oRestdCtYPUL1YIACNAEvNettoZd68PrN20Ir9zw7vHDOzZXfs75fBG9AYej3mZnjLlYAHTL4cmC5SAAAr4g4K1uRZv2LZ808fHd54wvhLpyqOjemwYPn1fpliWHt9kZYy4XAN3yxa8cigABEHBIwEvdipzcPPWGMY9WJb/98XLFQ9cPmlbSFHW4J7Xl3mZnjLleAHRL7czALBAAAX8TsKJbn91/VWjmB/Rf8Qy/DIufO770zoKRffKerU3aN3QdXJo/4AerG1JfxhttPVtfU7m54J6JS2qSkxg5aIOxzexNtWXr1qwNr3puwdyC39c4kVhxAeQ2oxdrt28q3vp6yctLFi5cs+fLFCm1/ct0S9RftQyYBQIgAAK5J2BFt+p+ftXXpu/XpVutbz9wXWjsog+TDoaRMxsmDhj15L7ka8ba6ytLd+zdvmDk8IerUqPkoHVOtrJHL+xctrKqOZattXpR/o0ztjRa1I5UpZICqG127Cv43l2rYzZNV/Y+dvOw/3r9vKW3pjLdEvU3VTeegAAIgIDHBKzolsyf0NL7ra4jK2/vc82cXW1JAM3bZg+99v4drYxFo2mX487ap25O163YdHIwGUjlp73sHfsLxgybVnwuVt6VPQtHDpm+9aJKOvMcpQKythk5XbF2XcUZQyk73lv4za/P2haXUHN0ekSmW6L+0hExCgIgAALuE/BOt+qWj+8/oTBlvNu6e/6IQVOKz0cjjVuKyltSJLKu3fFxcjC1ROFJl73skb81Hj8bv20k2rR1xtW3PLHXpiGjUgG8bbbVb5qZP/mlTy3ewALdUjgzMAUEQMD3BDzTLda+97ExeYvj/3EVba753dRv9Ru3uKYzcrokXHq2+w0Xee0mBy2xdpLdSNRWu/SO2+Zsj735sZQ4OVmlAGKb0Qu1ZWsWz50xu+D1gy3dlJJRhT+hW0I8OAgCIBAQAt7pFouerSiY8evwznd3FIfD2w4ce3Pu7dMKy14p3Fjd/W6LMeLazRm0RtxBdtZ16o15k+a+1mDx/U5mgQoFkHuPRek4tGzC1XeFP0vdrpIZm34F3aK5YBQEQCBYBDzULQNUpPXLhvpTzYnLb1fzmVNNqTsw4iDJazc5aB28rezRC1UrHlmx56sIY+0NdcccaZekgMxtdh4vX7Xm7VPxG0E69iwcERpfeJi+S4ZGAd2iufSU0Ss1mzfXZv369JS96d4HWOkm6m48j3VLvtnOGuq+DGpQHsv6jOzs0YvV659ZXdHwxZdfnDlxaPuS1e/Z/P8tpVIyszeXzRrxnWer2mNLW7bPHjpsZmn8FhGlYIxBtxRBBXTa+dW3/Wv4QkCLd7lssHIZuOZ0ftatruO7wkufui+vX2jM9IKlq8qPGG8uyEHNUGLhiERdDa9MvqFvKPUY+OOixNsf7QUQ2Vn74a0vPFf0h6qPP91fMv+uHz1aftraTfjQLe1t8lVAXIvV2wFW6qz8ONPPuuVHXl7X1Hnx84/er6qu+/PfrWmWUXfP1y2NZo8aQ7nlQmn5WqxxjxpDuYLLS1Z6N6iXvNfXN9X80C1VUsGf17N1S6PZo8ZQbrpQWroWa9yjxlCu4fKKld4N6iUfpCscdCtI3XJWa0/WLY1mjxpDuetCaeFarHGPGkO5iMsbVno3qJe8s2uL26ut6JbIv86GP6HbW+31+WS6Jeqvz+HZMXuk3C8ZY+JQsX8vEx6VUY5xpTgaaThJDpr4R5s+3PrbwuXpj0V3hfrcvTh9ZHnhb7d+eNH8MT9JVRQZmxvkYOHtUVIY5c9JOnlm4sohK+N8IHFRpUrPLhIyGV8ayiiMqoFMkYkrCK+s6JbIvw665f9uy3RL1F9/786G2SPtfsmYJBQjPSrJQQOZOBppOEkOEvibD5ZvLFqf/lgxacDAySvSR9YXbSw/aDYDE1dFkbG3Qe4q3h7FhdGrKCfPbFy5Y8VoG1W6VMn5wMHF2aCYlfHf2YSdKSdFNi//v7aiWyL/OuiW/3st0y1Rf329Oztmj/ENZX5CzrhdVWabSXpUkoPyaKThJDmohF/1b1/SPRrZMsnY2yBvFePsUVIYZ5W5WgVaWlmZcNnbIBeXOb7CiUrWIEqhQM0/U6Bb/ulFrivpubql4jaZeSFOsDYNyn0jSY9KcpAxebR4HaThJDkoOkeUr8U2cNnbIGdV9yYy92gfl6mP3SnoZ1pZUbqSSGtpgwJcpg2qsjJuXkyzMxWkoEH5dBS65dPG5KCsHqtbSl6Xpt98g7B5UMU3MtEb0qMyc1AejTScJAelZ4Tqtdg+LqMEqxuMl525yhij9mgTF9VHCS2trMgTyeYGObhsnqgU5AQZc0ckyHx1GLrlq3bktJieq1sqXpfm33zO5UbJNpP2qDQbVyq4UMZ6ThpOkoP8U0T5WmwbF7FrlQ2asXRvInOPKtGMtZmrcqlbKqzoEymxx8xSVTZI4SLOXpVQZA3GH7B1OKx2N9H9Z9At95l7lbEH65aB1JLZY6IHxOVAIRQjPSrJQVE00nDyH/ZdKNV1S1QVn4zlDcZCEavIjaecNnl9FK3i9DGxF+KHVlYm3RKVKjlRCVxG+ZwN8lgZK7gnEicFQcm/Q9At//ZGd2U9XLckuDLNHhOTyUFJINKjkhyUBCINJ/9q34Wy45PSsoO6fHWzydjZoHErNuXnSW7cfLd+Fj7Rquxqs5aaX2plZahEhmOqqFRzLd0jNC7jeGb87hX8Z5wa+Cn4oXx4BLrlw6bkqKReq1uU2aNdo0vSo5IclHeRNJwkB+WxNM4gcNnbIHeVvT3Sq4hqNbJQCEUVQJcqCcbBRcWXRIodpmrgpFAJ56853uuWt/5a3mbX61QmO7N6rW7JwHh5vJMynCQHvawyB7nt7dHeqhyULw/ph1L9UIOclI0Z3uqWt/5a3maPOS/sWz5p4uO7zxkeuVcOFd170+Dh8yodfaOX6BSAbono4BgIgEBQCHipW976a3mbnTHmegG51q2Wj0tXLXtR8li2quzApaD8dqBOEAABPxKwolsnnh4a+s2h1H0/Gdux4Zch9iKLvR2hjOAoN7CMUtRe2MzO8VtTy5kxS1wAaSNGGo5lBBW+kOmWqL/CwPGDkROvzho3epTkMXrcrFdPWP8OFoX8mAICINBLCFjQLdbyxmOPbD1Hg/m/T5//jxtvua+klT5MjMr8tThWWhy3LiKBcMhWdk5JwkS8g8IC6ESU4RgvPDV+edeD3/7mdxfu4d1yJuovFQ9jIAACIOAFAQu6FT25aFifhbz3Wydfunvg9Q/+j/LX1ku8yBgTWWlxPs2gDtBedlFJ6rljM8UF0IkE/mxK2Tuqn/7ngflLPumkZwv7Sy/BKAiAAAi4T8CKbol8VyOWdUtqkiaw0nKuW/ayC0qy2DqJvZg4UbrhmIW8Mt0S9VchTaQ+fOeQviHJo++Qu9cdxd8JFXhiCgiAAIeAZ7qlZJKWKNpkpeVYtxxlN6oylcThyx2WW7HFl2YlEhiOcVMlD+RYt1jb0YriTRslj02bK462JyvCTxAAARCwTsA73VI0/iKttJzrlpPsZEmW0avYi3FtxDJNzxRz51q3FMvANBAAARBwRMBD3TLqFvhrxbbFsdLSoFu2s3NKstUF4fazE/ENxxRzQ7cUQWEaCICArwl4rFtCNnwrLetuXcJE5EEyOzlILnc4SCTiGI6pJ4JuqbPCTBAAAf8S8K9ucay07Lp1WWwBmZ0ctBhYaTqdiDIcUwqXmATdskILc0EABPxKwL+65Vdi3tblxHAMuuVt75AdBEBADwHolh6OQYgC3XKjSxqdmjWGctfB2QJnjXvUGAq4LLSQMb3kVVJDt1Qo9Yw50K1c91GjU7PGUO47OCty1rhHjaGAS7F98Wl6yaumhm6pkgr+POhWbnuo0ShZYygvHJyVOGvco8ZQwKXUvOQkveSTUeU/rejWZ/dfFZr5AcdX16pfhrw0zNBMQKZbov5qLiUQ4Tref2bsILEBSN9BeYurE36PEqNkyg86Sg0yxiShOObOPNtlSbSLtds3FW99veTlJQsXrtnzZczLhLR1zm6aRT5ZyyVVUWR4VUlC8XBRKeTwSVzUYNZ+mfu4OFXZxEVhFIcy3rlSNfBO+2xigtdWdKvu51d9bfp+6JYAp68PyXRL1F9fbyxHxXV8FJ6SnzdW9MjLn7r2k7hrldAomTHSD5ocZEwYivZcZozxbJeF0chV3BSZoK3xyVwr3iOJi1uVcIPcVXRHJPBJXPRg1n4ZcxkXtypbuGiMwlAGAPqc5Jz2JmKCASu6JfKvs+xPKKgJh3JDQKZbov7mpqIeFFVslJzYKPl5edOgOBTtuWz8eet0xdp1FWcMFe14b+E3vz5rW7ORVhyNXMVNoa9fkqriiTLJ8KoSh+Kt4nVEHI3ERQ/qYyVvIoWLV5V4gzxc5Lg4lFEU55w0DmU21yot6JZVYsGdD93KYe8kRsnxzOTvqmlQEkrsuWzcCVe/aWb+5Jc+jX9xtiRaCkn6KmmK1Cq7T5SqyiLDqUoSirMqUXhWCsYk0VL7TcclHkwddfBEqSrTXhIJM0uVhOLhosYlodL3m1mDcYRXbfoq/nPoFp9NTzsC3cplR1WMksnfVfOgSihjK1mey8Z/J1yoLVuzeO6M2QWvH2yJxrcrj0atSqAyp9DEUF6V4NKWWZVKKBoXlUIejcRFDmpixZiSD7j5RLJ5PsTLzoTcvZW0cTkrzjkJ3ermiWcSAtAtCSBnhxWMkokrC3XpVDJ95nouG38nPLRswtV3hT+Lf9OaQmGxnWeuMv46deqNeZPmvtYQf+PmjI5ptUJVJC6iKoVQxKpYRUQKlWjGWhMu7qBp7zYGFKoi9pJIlFmqQigeruxxlVBkDeRpbwEL3m9ZgBXwqdCtnDdQaJTM+V3lXG6EobI9l41/vx4vX7Xm7VPxm0Q69iwcERpfeDh1ExUvGn8VkUI7Pl5ViUQEGW5VwlDcVby/VvGikbj+ISSvERqvKhIXWar0fIiF4uGixwVViWogmmsBFXTLAqyAT4Vued1A0g+aHBRVSnguM8bs2S5zVtEpREXl4lg2GXtVCVdlp5Bsg8T117JZI77zbFX8W+Vats8eOmxm6bnEH2kl8bQeztwLWapCVTxcvHHRFkQ1ZFYrikIdg25RVHrmGHTLw76SftDkoKRI2nPZ+C+Qw1tfeK7oD1Uff7q/ZP5dP3q0/HT8vZc4HrWKm0IcSudRgoy9qviriBTyHVC4bJKXJ1OfQe2FLFUWkoeLNy6JR9dAVSsJlH3Ye91y39sqnYG32d21QYNupXe+Rz7vvPj5R+9XVdf9+e8qmpVEYG9VcnWv+0niIgc9R+OHqnJSg7e65Y23VfJs8ja7+zZo0K1k5/ETBFxB4oMAAALTSURBVEAgyAS81C2vvK3i/fI2O2PM9QKgW0H+TUXtIAACSQJWdEvkX2fDL8Mzb6vY3m1mp0y6kiyt/RQXQPt6UWZf6llluiXqr3oWzAQBEACB3BKwolsi/zrruuWdt5VB1FZ22qTLXoPEBZC+XuSghewy3RL110IaTAUBEACBnBKwolsi/zrLuuWht5WS3xflrEWadNlrj2T7VHaR2ZdSETLdEvVXKQEmgQAIgIALBLzTrbrl4/tPKKxLfhKudff8EYOmFJ+PRhq3FJW3pG9dt7eVoVv2slMmXemVqj9XLcC8d5MBnXJS6JYyKkwEARDwMQHPdEvJcYv013LsbWW0w4mzlrE+zaTLXnflBZCOZ+SgYgXQLUVQmAYCIOBrAt7plpIJW4Jdpr8Wxy/HGmcHzlrZJl3WEidnqxaQvffYenIwGZn3E7rFI4NxEACBIBHwULcMTJ54W6X6Yys7bdKVimnpCa8A0tfLsQ0adMtSczAZBEDApwQ81i0Bldx5WwmSpg5xstsx6UrFVH9CZndsgwbdUu8AZoIACPiXgH91i+P6pcHbSqkblLOWTZMupXyZk6jsHCCZC0WvoFsiOjgGAiAQFAI+1i0DYU68rZR748PsTkqCbil3HhNBAAR8TMDnuuVjcsErDboVvJ6hYhAAATMBnbo1INS3/8C0x+CbH/njFXNKjLhEoLN2yfivp/VjYP++oX75Sz6JfwuuqYgoPndsYoIBEAABHxKwolsnnh4a+s2h5AeFMzcTbTnw1saizMeG4veUvgIoMxJe6SIQ/ar6v1/ObEnRy2UfnOd8eVxU1F9dNSEOCIAACDglYEG32OUDpa/VXnKaEev9SgD99WtnUBcIgEA6ASu6lb4Oz0EABEAABEDACwLQLS+oIycIgAAIgIBdAtAtu+SwDgRAAARAwAsC0C0vqCMnCIAACICAXQLQLbvksA4EQAAEQMALAv8PpBZKGB+ULMEAAAAASUVORK5CYII=)

   ==如果矩阵A有线性相关的列向量（矩阵A不是满秩的， rank < n），det(A) = 0==

   ==反之，rank < n），det(A) = 0，矩阵A有线性相关的列向量（矩阵A不是满秩的==

   把矩阵看成一堆列向量/一堆行向量，矩阵行列式的绝对值是 各个向量围成的平行四边形（向量在2维空间） 的面积 / 平行四边体（向量在3维以及3维以上空间）的体积。例子：A = [1 3    ,  ==det(A)的绝对值，就是图中阴影部分的面积。==



​              3 2]

 ![img](data:image/png;base64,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c3QwGTLEvMmwude5GuuwPiaVxfv162dZVkxMDK6ECQaDeXl5jz32WLdu3eRz5uPHj48ePbpatWrvvPPO0aNHJ0+ejE+5Qp87pKen41e2ZRE3a9YsNjaWfQiLcsAAx2C4kGMFyKYJSImCGbMFSoja8uXLe/XqhV8SU9mhfPnyL774onxDoWY8GAwmJCQ0aNAgLS2Nl1N+fv6qVavGjx9/6NAhLJ60tLSGDRueddZZ33zzjanDSwhVUlNTH3744TVr1kiJ3++XL78ByBWTderU+fLLL01NxjgGyYUcK8DsG5comHUkVgDXZYBjHkwVs1opOXcIBoPffvtt+/bt161bt2XLllmzZq1Zs+bGG2+cN29ebGys3E4jhx06O8i3FXwC3K1bt5SUFPYhLMoBAxyD4UKOFSCbJiAlCmbMFih2taSkpF8vP7/yyiv5Z8RUdujQoYP5cQPW6CeffFK3bt2dO3fyIv75558vvfTSmJiY999/H27Zt2+fZIf//ve/qK4CwMFg8Oeff37qqafwoXUwGExLS5s9ezY3FAwGN2zYUKdOne3btysphbEySC7kWAGyaQJSomDGbAEX1UpPdggGg7t37162bNnKlSv37dsXCAR27969cOHCdevW8fUOIbKD3+8fPXq0rF3r928r5JZt9iEsygEDHIPhQo4VIJsmICUKZswWKF61ZcuW9erVq3r16hhSTrtSKB83qFUOPwSDwV27dtWrV08+FIQxMjIyOnToMHjwYD53+Pzzz88666y//e1v8vqfnZ0dFxf30Ucf8ZWyUDh27NjIkSPffffd9PT0Y8eOHT16ND09/ddPQBctWqRsn5SUdMUVV9jebQE1VQX9dwi46GfbplnfFuB+MlCqsgMfJMc44NCfO2RkZOBthVWQHfBzeOxDWJQDBjgGw4UcK0A2TUBKFMyYLVBcasnJyVOmTGnTpk358uWt37+kkNQgFztFRET4fL6qVauuXLky9H1Tx44du/766+fMmaMc+MEHHwwfPhz3TWVlZfXr169GjRoff/yxTP2mTZvOO++8Bg0a7Nq1CwtAdmVlZT333HMXXHBB8+bNWxT8NW/evHHjxueff/7atWtVQy+88ELnzp3xqTakFGa73riQY4hIoWyaAO913pyLamUrO8i1sbfccsu4cePkqy+eks8//7xq1apYxD6fr1u3bvJzeOxDWJQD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)

完整的计算行列式的公式 （最多手动计算到3*3的矩阵，更高维度的不会手动算了）

​    A是 n*n的矩阵；定义 A\i  ,\j  是 (n−1)×(n−1)的矩阵： A中删除第 i 行和第 j 列后的矩阵

 

![img](data:image/png;base64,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)

人工智能学习数学的目的：知道在算什么（概念），具体怎么计算的的代码早写好了。

行列式在算什么：面积 （2 * 2） / 体积 （3 * 3 以上）/    矩阵的所有行/列向量是否线性无关

 

几个计算的例子

det([1 3

​    6 3])   = 1*3 - 3*6 = -15

det([4  3389278

​    0  4]        = 16 - 0*xxx = 16

np.linalg.det验证

==#较大的矩阵，计算行列式，会出现误差，尤其是秩不满的矩阵==

给定行列式的值，计算矩阵内的值：

det([x 4

​    1 x]) = 0; -> x*x - 4 = 0; x = 2/-2

 

det([5-x -1/3

​    -3   5-x]) = 0 -> (5-x)(5-x)-1=0 ; 5-x = 1 / 5-x=-1 -> x=4 / x=6



上面的矩阵可以看成 A - x * 单位矩阵；  这个矩阵行列式等于0的方程用于计算矩阵的特征值。

 

==矩阵行列式的数学性质：==

对于n*n的方形矩阵 A和B 

|A| 值的n的行列式，这就是一个数字

 

​            \1.     |A| = |A.T|。

​            \2.     |AB| = |A| * |B|。

​            \3.     **|A| = 0** **当且仅当** A 为奇异矩阵（如果 A 为奇异矩阵，则它不具有满秩，因此其**列是线性相关**的。在这种情况下，A的列空间对应于 n 维空间中的“平板”，（少于n维空间的平面）因此体积为零。）

### 矩阵的逆

==np.linalg.inv （）==

输入矩阵，输出一个矩阵

==计算矩阵的逆，针对方形矩阵（和行列式相同），输出的矩阵和原来的形状是一样的==

如果不是方向，没有逆，会报错



3x=1 ->  3的倒数 乘 *3x = 3的倒数 乘 1  -> x = 3的倒数*

不一定所有的数都有倒数： 0x=1，0没有倒数-> 这个方程无解

矩阵类似：

Ax = b， ==A的倒数 乘 Ax = A的倒数 乘 b==； 矩阵里A的倒数 乘 A得到的还是矩阵，是单位矩阵。 矩阵A的倒数 换个词叫矩阵的逆（inverse）

这个希望 A的倒数@A能把A消掉，但它结果还是个矩阵

==A的逆@A = 单位矩阵==

==单位矩阵@x =A的逆@b==

==单位矩阵：对角线全是1，其余地方都是0的方形矩阵==

==Ix = inv(A)b -> x = inv(A)b   （单位矩阵@任何矩阵 Z==Z ）

矩阵和矩阵的逆做乘法，它有交换律，左乘，右乘得到的都是单位矩阵

更广泛的情况：AB = C； 我可以在AB和C的左边都乘一个A的逆，把A消成单位矩阵，也可以在AB和C的右边都乘一个B的逆，把B消成单位矩阵，但是因为矩阵乘法的顺序很重要，且矩阵乘法不满足交换律，**不能**AB左边乘一个B的逆，C的右边乘一个B的逆，然后这个等式关系还能继续维持。

![](C:\Users\kangw\Desktop\学习资料\Pictures\矩阵的逆，交换律不成立的时候.png)

==inv(ABC) = inv(C)*inv(B)*inv(A)，先穿袜子，再穿鞋；先脱鞋，再脱袜子==

==上面等式成立的前提：A,B,C有逆 （可逆，invertible）==

矩阵可逆：n*n的矩阵，矩阵的秩一定是n  -->行列式不是0；否则都是不可逆矩阵

==矩阵可逆的条件：==

1.方形矩阵。

2.满秩（线性无关，det不是0）



矩阵的逆**不是**原矩阵里所有的数都取个倒数，

A = [1 6             A的逆不是[1, 1/6

​    7 2],                       1/7, 1/2];  这两矩阵乘积不是单位矩阵

```python
m=8
A = np.random.randn(m, m) # A不太可能没有逆，很难正好随机出线性相关的

Ainv = np.linalg.inv(A)  # 求A的逆

idm = A@Ainv
```

==矩阵的逆的数学性质：==

 \1. ![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHAAAAAnCAIAAABYCVtTAAAEuklEQVRoBWP4PwqoGgIMVDVt1LD/owFK5UQwGqCjAUrlEKCycaMpdDRAqRwCVDZuNIWOBiiVQ4DKxtErhf56dHDJhgs/qOR66ppGJUdBjEEP0D8vbt9+9YeaVvx5cXhBZ2d7oiFT6KJPSAb/eXbr9lskPnFMXKYRp5sOqlAC9MfVRSUlC68SSkd/nu+bNmPXG5Jc92lRKAdqgP7/fGZmcf36+79IMgeiGItpZJhCmhYifY0UoO8P1odmr35AMHm+3Vmsx23ZfIpQuKO4F2sQ/Lq5MD1hwtlvKCqJ4WA1jRiN5Ksh1tfwAP12otkrbtEjgsH5+XhPgAovg1LO1s+kuA5HEPy62hcYPO06qakUh2mkOIg0tcT7GhagL5bHWBbu+UrImh+XZ9VMmF9pzMQdtuAVTPGvy91ufCwMGIBFJnXtR6ginEHwfHmsWdbW91BlxBj1//9/nKbBnERdGquvcVgBCdA/96d76xbuJZT3ft1dUt994O2dKV4cbE7dV+Dp6tvD84f278UA+49ffwezFncQvF+XrBO74iVUIRFG0TtAcfka5jVUGhKgz+cFysSuhiUTVBVw3p/nG1tbN7/48//jynghJu2SvQTTM1zr//8fwZUSLL0iSfz//3xOgHzqRpIKEDymoRhNBQ6pvgYH6NdduYpW7VfhKQ6rO97t665fdh9Uxn7dV6rNJBS/EmvwYOr9fHZlT3OJnyqDqn9Jc8/Ks+hB9+1IhZ5JPbF1HCHTMO2nSIRkX4MD9PlMD4bARfDsic0FX09NqpkDbVD9utLjzMbhNeUOwRoMm0kYYn8eTHYXiluN3EbFUEOqwLdjjZa8TBilOooAk2joHHACwW04Gb4GBeiv613WQgnr8fjo17VZZe27HjyHgtszgriYTGuPEipzcbsURebdgiAG71kvUMQGA4csX4MD9GKrmWjyRpwB+uf+8urMymYEaMx0FmeQSd+AnnnJDIVPS8JYPKc/pU56J9MNmNrI9DUoQP/c7XfgiFqJI0D/vNjS3rbpObJ3f5xrtWHhCprzHNMZ5Ii8nOPLEryIQJVImsF/7u+a3t6KSALYWK2dS47jLObI9jW4DP24MorLdQr2Rv37g33NK9CKmj9PZwdysNi1nyeps4QrSH5dbrNWzd9NSpsBl1Fw8T/3tk9uqicAWucfwTWYQL6vwQH663KrhUoBlmbor7srM8ObMcvKz+tSJZhUC3ZQJRA+b0iR8Zr2EDkLwANmQBgU+RocoP+/7StSt++5heynHxcXFgRbK/OzCRuE9e5HxOSvG6ubs6PsFLnZuJQdYnIn7EIpDMgIgB+nG8ztOhC9BDKMoJ4Wyn0NCdD/345UGLlPuoscotRzJV6Tfl3udHHpvoy/DYzXhMElCQ3Q/7+uTfK0qztBlUKRFB9+PVLtEkXEmAwpZg6oWliA/v//9XhTQOoK7DUTrZz468bMmIiJl+gejbTyz///KCtHvp6flJA+l+SxNLJd9/lUb0LGwhvDKThRA/T///9vTy9ftI/Saoa4EP51d9uC9deo0k4gzkL6qEJkefrYN+xtGQ1QKkfxaICOBiiVQ4DKxo2m0NEApXIIUNm40RQ6GqBUDgEqGzeaQqkcoAAR0v7xdIPw6AAAAABJRU5ErkJggg==)   A的逆的逆是A本身

 \2.     ![img](data:image/png;base64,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) AB的逆 是B的逆乘A的逆

 \3.     ![img](data:image/png;base64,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) A的逆的转置 是A的转置的逆

==np.isclose（）判断两个数在一定范围内是不是接近的==

==np.allclose（）判断两个数组内每个元素在一定范围内是不是接近的==

随堂练习：

```python
对角线方形矩阵，只要对角线值没有出现过0，这个矩阵可逆

它的逆，还是个对角矩阵，对角线的数据是原来对角线数据的倒数

\1. 对于2*2的矩阵 [[a,b],

​                    [c,d]]; 逆矩阵可写成公式：

​    [[d,-b],

​     [-c,a]]  除以   这个矩阵的行列式 (ad - bc)

​     

​     创建2*2矩阵[[1,2],

​                   [3,4]]  应用公式求这个矩阵的逆，

​     验证是否和np.linalg.inv(矩阵）的结果相等，

​     验证公式算的逆矩阵 和原矩阵做矩阵乘法，能否得到单位矩阵

 

\2. 用np.diag函数生成对角矩阵，对角线的数字不能为0，然后对 对角矩阵 计算逆 np.linalg.inv

   能否观察出对角矩阵的逆的规律
```

从刚才的练习看出，2*2矩阵的逆用公式写，会直接除以它的行列式，对n*n的矩阵也是如此，所以只要行列式不为0，矩阵才可逆，如果行列式等于0，则无法除以0，矩阵不可逆。

而一个行列式不为0的方形矩阵，一定所有的列/所有的行是线性无关的，-> 它的秩为n（满秩）。

行列式，秩和 矩阵的逆的联系：

==行列式不等于0  等同于 满秩 等同于 矩阵可逆==

==行列式为0     等同于  有列/行线性相关，秩不满 等同于 矩阵不可逆==

 应用开发中很少算矩阵的逆，因为计算矩阵的逆过程复杂，对大型矩阵很耗时；而计算过程因为浮点数计算/舍入误差，算出来的逆不准。 但线性代数需要知道逆的概念。

### 正交矩阵

如果 np.dot(x,y) = 0，则两个向量 x, y正交；一个向量的长度(向量内所有分量的平方和开根号/ np.linalg.norm(v))为1， 则这个向量被叫做标准化/归一化的向量。

一个n*n的方形矩阵U，如果==所有==的列向量两两之间是正交的，且每个向量的长度都是1， 那这个矩阵被称作正交矩阵。

==正交矩阵U的性质：== 

​            \1.     np.matmul(U.T, U) 和 np.matmul(U, U.T)相等，都是n*n的单位矩阵。

​            \2.     对任意一个n维空间的向量x, Ux 的长度 和 x一样。U乘一个向量得到的新向量长度 不会改变原来向量的长度

随堂练习：

2*2 的矩阵， 可以通过这个方式构造出正交矩阵，

![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAKIAAAA+CAYAAACoVsAjAAAMH0lEQVR4AeycBYwUTROGa/hwlwCHu7sECcEhSHB3DcEhuLu7S4IGd3d3C24BgrtrsCD/f09/zGXZ7/Zub+VWri/pHemenu633+6qrqq5SP/TfxoBL0Agkug/jYAXIKCJ6AWDoJsgoomoWeAVCGgiesUw6EZoImoOeAUC/kNEr4BTN8JRBDQRHUVOP+dSBDQRXQqnrsxRBDQRHUVOP+dSBHyKiAcPHpTs2bMHpX79+rkUDF2ZbQTcjb1PEfHbt29SsGBBOXDggEp9+/a1jZzOcSkCRYsWVZiD/YwZM+THjx8urd+niEjPY8SIIQEBASrFixePW+GSAt2xcvbsWRk0aJDcuHHDne/0iro/ffokc+bMkUWLFsnXr18levToYuKeKFEil7fR54jocgTsqBASzp49W44dOyZdunSRYcOGyYMHD+x4MvyLbNiwQZImTara6ujbHz16JB06dJAKFSpI1KhRZcqUKY5WZfdzmoh2QIV+tHXrVmnWrJnEjBlTPnz4INevX7fjyfAvki5dOilSpIhavRx5O6tfr169pEqVKpI+fXpJmDChIvXnz58dqc7uZzQRQ4Hq48ePMnLkSKlZs6YaFLO4t4rnfPnyyebNmyVjxoxmU8N03L59u9y9e1dKly4d9Nz9+/cFUR10ww0nfkFERCf6W7t27aRFixZBeg14McPXrl0r5HXv3v0v/Y68JUuWSNeuXWXgwIEyceJE+fLlC48FpTNnzsjjx4+lVKlS6t779+/VQGXIkEFde+qHiUCbO3XqJEOGDJETJ04oXW758uVKfbh8+bL8/PlTIBb93r17t9JxWe3oZ3DEAg+eL1mypCRJkkR17dq1a5IqVSqJHTu2unbXj18QccuWLTJ8+HAZM2aM9OjRQwYMGCCHDh0SxAkDBXgo3mw0GLyTJ09yS+k+8ePHl2nTpknHjh3l4cOHAqlV5p8fBpABQk9CP2QgqTdlypR/SoT/4UGgfjpu3DjBasAOlk0E6gL6HCvhxo0b5cmTJ/LPP/9I/vz55c6dO6qvWB3Gjx8vz58/V3hZt5z+nz9/XiAffSUtXrxY6GusWLGsi7v02ueJ+ObNGxk1apTUqFFDEiRIIFmzZhUUdmb1zp075erVq1KmTBkxDEPlFytWTEaMGKFI+vTpU1WWgUIX6ty5s0SLFi0IYFbHmzdvqrqHDh0q/fv3VyIvWbJkkiZNmqBy4X2CugBhmCSc16tXTxEO4tGuOHHiqCYZhiG0NSDQypAiRQqh74ZhCOeQjQmlCv75gYicMlnpa6tWreT79+9Bz5EXphSGwj5PRHZ4rBAATr+jRImilHU2FeRhaogeaHogz0ymztOtWzeBaOhVyZMnV6sog2mWY5Bv374t5cuXFwYTc9GVK1cUManXLOfokRWK1ZiVx1bq3bu3Wqkt35EtWzZp3ry5tG7dWonN+vXrKzFsWcb6PHLkyGoyWt+3vGbSMpFz586t+vv69WvBXFa2bFnLYm4593kiAlT0QKIFZ2CFlIDJgFuix6BEihRJ6VQYaCHmpEmTlPhiMMyylGGlRDRx7969e0rksXHh2tlEu9FPp0+fLrYSojR16tR/vQr9Dgnw6tUrOX78uKBeoJb8VciBC/Cir4hhVJRdu3ZJpUqVxPr9DlQd6iNhJuLbt29l9erVggKMfoK+Eepb3FiATQOiFzFskhHTCuLZnMkvXrxQLQBcdCfATZw4sSxcuFBY4SAbq0rhwoVVOfMnbty4kilTJnVJ3bNmzZK2bdsKK5K66aEfJADENQxDcuXKpWx+TC5nm5MjRw5lN6Sec+fOKWx69uwZ6kpKeWeT3UREYR88eLCgR+XJk0eYqTS8atWqwmbB2YY4+jwDMHbsWIFs7Iwh19KlS6VcuXKKMBMmTBBE8MyZM9WAQSh2mYZhKHFGn/AesCIi3hFNZltYserWrSs8i4jMmzevoDeZ+Z48YlxHj1uzZo3MnTtXENXoeGzO2OWj02JJQH/etGmTbApMnLN4kNhls/Fik2P2o1ChQoL0YGynTp2qJioT1sx359EuIqIrNWnSRLl52EUxWBCAlahPnz7C7o1Z6s6GhlQ3ngRWwMmTJ0vt2rXV7pnVjGfYtCBiGjVqpEQvOhn6I3kAzkpavXp1RdbRo0cL4ok8M1WuXFkYOERfmzZtwmV1MN9t65gzZ045deqU2vli71u5cqWg5yJC161bJ4zX6dOnlV8eCwKTlMQ5Cwl2QsxQeIvQe833IJLnz5+vVn0mM5saM8/dx1CJiC2KFYQdFrPNeqAwF9CpW7duubutodYPqCTrgoZhKGM0K5xlHteG8W8eg2CZZ3lOHmUt73nynEWARJtYsSw3WM62i7rix48f7hMuVCJi0EUnxPdorjLWnf3165cy8lrfd/5a1xBREAiRiCj3iDzsc4RfBQfKu3fvlF6BWAguH/MIGxtb5gnzPiIluOf1vYiBQIhExKDLDhTrvOnysYbl6NGjwlKOg9w6j+ssWbIIuhu7vJBSnTp1KK5TBEUgRCIictlFodyjk1hjhB0LX2atWrUEM4p1vr7WCNiLQIhExHeJjY0NC2Ia0weiliMvWLVqlUBWRG9wRKUMnglsUaYItnXEvEB5nSImAiESkV0ZdjT8mhAQmxw7ZAIItm3bJitWrFC2JqIzbMHHrppoj5DEMnl4CmzV4Q33MdwTaECIFZPPG9rkbBtYXLA1EgxCNI+z9TnzfIhEpGLEbsOGDZW/FRL+/v1bIOHhw4dlz549glGbDlHWGxO2wqxZswors6Ptu3DhgvChFnZEzoluCWtd3laeMcOOiGEcKTXMw1HnoRIRuyFeBWYMXhTsdHxJ17JlSxWtjEjF7edtQJvtoa14RFAxzHthOaIHo1pAQuqg/3v37g1LFV5Z1tuizkMlookiRt3ixYurTzlx9+FVQewSSuWKSBTzPa4+EvKOLguJHKl73rx5gv0Uz4X5PFE9GPjNa1874nnxtqhzu4loCTbiGmKyKuLftczzxDk6G9+UEBSL/5QgWVYybJwEKrCi44e1vEbnJXIbsWRL73v58qWKV0QSEOWDOCM6B580lgR39pV3ob+Bb4sW/h917hAR+bqLYFICBhDd7hwQe+pGZ8PFSOACzn5ICDkJb4c069evF9QHrgsUKKCCNPA5lyhRQn0iwCbkyJEjYv1H8Ch+WXzVEBbvEmFjRN8YhmFd3KXXBJIwofBxM8HwEx86dEgF9OJq5WVsGtloEMjq61HnDhERELwpsaMleIGQLnylRNugyzFJMLSbUddcp02bVogzrFixovrskpUdg/zFixf/0yWImC5dOvX5KJEuSAIiliHzfwq78EZEjDr3CyI2aNBA6XGEwuMBIkLIll3T5AukNM9tHSF23rx5hV13QECA8qdz7m4iooMSzcRqTttoK5+Iog6Qh06OaY08M93/86UdkxC1A53WPVHn5htde/QLIqJ8L1iwQJ49eybLli0TRDFizFmoIIAphtmgYa5q3LixIr2zdYf0PPooRDMdB5ZlaZM3R51btjUs535BRDYq+/fvF8RstWrVVHh7WECwVRYfu5m3Y8cO9f0GcY3mPXcdcZdilUDdMMmIz58AFH+NOvcLIkIIPvfEQEs0NRsTwv75thfFns8Dhg4dqoJJuSaCmWBezDrssolWJvgVUw11mYlNGQGmbGbYpFA/q5WZ764jakVEizr3CyK2b99e/VsMxGbTpk2V2xHbH1+j4TkgHB7DO3oW4WaI8kuXLgm6JeTCY8TuGKO1JbmIUMaNSf2YgajTMt+d5xEt6twviEhwhmEYwk6Z5EqCoJOFJwGt205/SNb3DcPwq6hzvyCi9SDpa99DwBNE9D2UdIvdjoDPEZEPyvFykPgHSm5HSL9AIcDGD8xJRDQRMK0yXPTjU0QsXbq07Nu3T/0PGjwdfAbqIhx0NaEgkDlz5iDc+fSDb6RDeSRM2T5FRIy8eDjMFJwSH6be68J2I+Bu7H2KiHajpgv6HAKaiD43ZP7ZYE1EZ8ZVP+syBDQRXQalrsgZBDQRnUFPP+syBDQRXQalrsgZBDQRnUFPP+syBDQRXQalrsgZBDQRnUHPf571eE80ET0+BLoBIKCJCAo6eRwBTUSPD4FuAAhoIoKCTh5HQBPR40OgGwAC/wcAAP//unBpgwAAAAZJREFUAwC8A61tyyr7VAAAAABJRU5ErkJggg==)

 

==Qx 生成的向量，看对x做了个变换：把x 逆时针旋转了 theta的角度==

==正交矩阵可以看成单位矩阵空间上的旋转，是一个新的坐标轴（Q是正交矩阵）==

```python
theta = np.pi / 3

 

\# 1. 通过上面的公式构造矩阵Q，np.cos(theta), np.sin(theta)

 

\# 2. 验证 Q.T 等于 Q 的逆(np.linalg.inv(Q))

\# Q.T 就是 Q的逆

np.allcose(Q.T, np.linalg.inv(Q))

np.allcose(np.linalg.inv(Q.T), Q)

 

\# 3.  Step 3: 验证 Q.T @ Q 和 Q @ Q.T 是否为单位矩阵（np.eye生成单位矩阵）

\# np.eye(2) / np.identiy(2)

 

 

\# 4. 随机生成一个向量 x，比较 Q@x 和 x 的长度（可以用平方和开根号，也可以用np.linalg.norm)

 

x = np.random.randn(2)

print(np.linalg.norm(Q@x) == np.linalg.norm(x))
```

### 特征值和特征向量

特征值的计算方式：

numpy计算矩阵的特征值和特征向量

==np.linalg.eig==

```python
import numpy as np

 

A = np.array([[4,2],[1,3]])
#这个计算只接受方形
 eigvals, eigvecs = np.linalg.eig(A)
#np.linalg.dig（A）生成结果是个元组，元组里有两个数据
#上面的赋值语句，相当于eigval 对应元组的第一个数据，eigvecs对应元组第二个数据
#可以通过numpy索引元组，里面是一个一维的，和一个二维的    

print("特征值: ", eigvals)

print("特征向量: \n", eigvecs)
#np.linalg.eig（A）返回后，
#元组的第一个数据，代表所有的特征值，特征值有多个（特征向量有多少列），数量取决于矩阵的行列数量
#元组的第二个数据，代表，每个特征值，所对应的特征向量：他的第i列是第i个特征值 所对应的特征向量。
#特征值可以任意顺序，但是特征向量（列向量）得和 特征值得顺序对应
```

输入是N*N方形矩阵

输出中的eigvals是特征值，存在多个；eigvecs的每一列都是对应的特征向量。

特征值计算的理论公式：

​    给定矩阵A，矩阵A的特征值 λ满足：det(A - λI) = 0  （A - λ乘以单位矩阵）的行列式为0

​     [4-λ  2     

​     1   3-λ]      -> 左边这个矩阵的行列式是0， (4-λ)*(3-λ) - 2*1 = 0 ; 把λ当成未知数，解出λ，解出来的结果就是 矩阵[4 2

​                                  1 3]   的特征值

 

 

对于2*2来说，关于λ的方程 λ会到2次方，一个未知数的2次方程

对 n*n 来说，             λ会到n次方，一个未知数的n次方程

 

方程n次，一定有n个解 （跨出实数的领域， 意味着根据方程求的特征值，可能会跨出实数的领域， 复数）

 

 

  det(A - λI) = 0 这是一个关于 未知数 λ的多项式方程，也叫特征方程，多项式方程很可能没有实数解（比如λ*λ+1=0）， 所以特征值有可能是复数。

 

[0 1  det(A - λI) = 0   ->  [-λ 1   的行列式是0， λ*λ + 1 = 0

-1 0]                                 [-1 -λ]                  λ = i / -i;   i**2 = -1



随堂练习：

生成2*2的对角矩阵，计算这个将矩阵的特征值；再生成一个更大的N*N的对角矩阵，计算这个矩阵的特征值，总结对角矩阵的特征值的规律

 

==对角线矩阵的特征值 就是对角线上的数字==

==对角线矩阵的行列式 就是对角线上的数字全部乘起来==

 det(A - λI） = （a11 - λ) 乘*(a22 - λ)**乘* *.**.**.* *(**a**n**n* *-* *λ**)* *=* *0*





特征值和特征向量在算什么？

==矩阵乘一个向量，生成一个新的向量，可以看成对原向量做了一个变换==

给定一个方形矩阵A，如果存在一个非零向量v和一个数λ，使得Av = λv，那么λ就是矩阵的特征值，v就是 特征值λ对应的特征向量

矩阵A作用在向量v上时，只是把v拉长或缩短（或者反向），但没有脱离沿着v的直线。

手动找特征向量的方式：找到特征值后，根据Av = λv -> Av = λ * 单位矩阵*v

Av - λ*单位矩阵*v = 0  （A-λI)v = 0, 注意这里的0是个0向量，不是数字

 

Av = λv 非零向量v

(A-λI)v = 0, λ是已知数，向量v是未知数了 解一个这样的方程得出v

非零向量v能找到，代表(A-λI)着这个矩阵的列向量之间是线性相关的->秩小于n -> (A-λI)的行列式为0 ->  det(A - λI) = 0



例子：[ 1 2    特征值是-1和3； 得出-1对应的特征向量是在[-1, 1]方向，3对应的

​            2 1]    特征向量在[1,1]方向

np.linalg.eig得出的特征向量会被归一化。



对角化：

现在知道N*N的矩阵，会有λ1 λ2 ... λn这些特征值 （里面可以有重复的，但重复的特征值对应不同的特征向量）

Av1 = λ1v1； Av2 =  λ2v2； ...  Avn = λnvn

把上面多个等式写成矩阵形式：

![img](data:image/png;base64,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)

**A@[v1 v2 ... vn]** = [Av1 Av2 ... Avn] = [λ1v1 λ2v2 ... λnvn] = 

​                               **[v1 v2 .... vn]@np.diag([λ1 λ2 ... λn])**

[v1 v2 ... vn] 特征向量作为列向量构成的矩阵，用V表示

A@V = np.matmul(V, np.diag([λ1 λ2 ... λn]))   

上面等式两边同时 右乘一个 V的逆 

A@(V@inv(V)) = V@np.diag([λ1 λ2 ... λn]@inv(V)

-> A = V@特征值构成的对角矩阵@V的逆

​      VDV^(-1)

从推理步骤中，注意特征值顺序可以随意，但确定好特征值顺序后，要和对应的特征向量匹配

上述过程是矩阵的对角化

\

```python
# 搞一个对称矩阵

A = np.round(10 * np.random.randn(4,4))

A = A.T@A
#对称矩阵得特征值，一定是实数，不会出现复数（虚数）
 

evals, evecs = np.linalg.eig(A)

 

\# 对角化：

A2 = evecs @ np.diag(evals) @ np.linalg.inv(evecs)

 

print(A2)

print(A)

print(np.allclose(A2,A))
```

![](C:\Users\kangw\Desktop\学习资料\Pictures\特征值特征向量对角化.png)



对角化后很容易手动计算 矩阵的n次方（矩阵的幂运算）/矩阵的n次方

同一个矩阵做n次矩阵乘法

![img](data:image/png;base64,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)

中间共有 n−1n-1n−1 组 V−1V=IV^{-1}V=IV−1V=I，全部化为单位矩阵后可直接删去。

剩下来的只是对角矩阵的乘积，对角矩阵的矩阵乘法的结果就是对角线上的数字相乘。

所以对角矩阵的n次方，相当于对角线上的数的n次方

```python
\# 计算方形矩阵的10次方

 

A = np.random.randn(4, 4)

 

\# 方法 1：直接用 np.linalg.matrix_power 计算A的10次方

\#                  np.linalg.matrix_power(矩阵，数字）

 

 

\# 方法2：

\#  1. 先算出A的特征值和特征向量

 

\#  2.通过 特征向量矩阵 @ （特征值对角矩阵的10次方）@ 特征向量矩阵的逆来计算A的10次方

\#    A_dui_jiao_hua= evecs @ np.diag(evals) @ np.linalg.inv(evecs)

 

\# 用np.allclose判断方法1和方法2结果接近
```

==对称矩阵的特征值和特征向量矩阵：==

对称矩阵：A==A.T (转置后还是自身）

==对称矩阵特征值的性质：==

​            \1.     特征值一定都是实数

​            \2.     不同的特征值 对应的特征向量 正交（垂直，点乘为0） -> 长度为1特征向量构成的矩阵是正交矩阵； 

​            U.T == np.linalg.inv(U)    正交矩阵的转置等与它的逆

 

对称矩阵的对角化可以写成 U@D@U.T   （D是特征值对角线矩阵）

```python
A = np.random.randn(5,5)

A = A+A.T  #生成了一个对称矩阵

 

eigvals, evecs = np.linalg.eig(A)

np.allclose(evecs @ np.diag(eigvals) @ evecs.T , A)
```

对于任意形状  m*n   的   实数   矩阵A，np.matmul(A.T, A)的特征值一定全部都大于等于0，即非负。

![](C:\Users\kangw\Desktop\学习资料\Pictures\特征值大于等于0.png)

如果一个n*n矩阵没有逆（行列式为0，秩小于n），那么它一定有一个0的特征值。

[1 2

1 2]   特征值0， 特征向量[2, -1]

 ==特征值的数学性质：==

​            \1.     矩阵的迹（对角线的和）等于 所有特征值的和

​            \2.     矩阵的行列式 等于 所有特征值的乘积

​            \3.     矩阵的秩 等于 非0特征值的数量

​            \4.     矩阵有逆的话，矩阵的逆的特征值 可以  （对应上）原来的矩阵特征值的倒数

​            \5.     对角矩阵的特征值 就是 对角线的数

### 投影矩阵和最小二乘法

投影矩阵的计算方式：给定一个矩阵A，m*n (m >= n), A的投影矩阵P是 

A@(A.T@A)^-1@A.T

```python
A = np.array([

​    [1, 0],

​    [1, 1],

​    [1, 2]

], dtype=np.float64)

 

\# 投影矩阵 P

\#                    (n,m),(m,n)->(n,n)

P = A @ np.linalg.inv(A.T @ A) @ A.T

 

\#   m*n       n*n    n*m

\#    P: m*m的矩阵

 

print("投影矩阵 P:")

print(P)
```

投影矩阵在算什么？得到A的投影矩阵P后，P的形状是m*m， 给定m维空间的列向量x，Px得到的向量，是把任意向量x投影到A矩阵的列空间。

 

灰色平面看成 A的列空间，  斜45度的向量看成x向量，Px得到的就是x向量在A列空间的投影。x在A的列空间的投影点，是A列空间里所有的点里，距离x最短的点。





Ac  c:[c1,c2.. cm]  # Ac 它其实代表列空间内的某一个向量

x ： A列空间之外的向量  x 在m维空间内的

Ac 正好是 x在A的列空间的投影的话

x - Ac 是垂直于 整个A的列空间的， 同时也是垂直于Ac的

![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAtQAAADoCAIAAABAaORYAAAgAElEQVR4Ae2d+XcTR7r33z/h/gcz97z33nPunPvDnDv33PE4CcxkAxIGQliSIcMSEmKWCUsChMRsJpDFYBP2JcYsw2Ywi43xhvG+29oXW5Ita7G1r9auXvS+ou2mLcm2ZKtbLenR4SSt7uqqpz7V6vq6nqqn/k8IPkAACAABIAAEgAAQYJDA/2GwLCgKCAABIAAEgAAQAAIhEB/wEAABIAAEgAAQAAKMEgDxwShuKAwIAAEgAASAABAA8QHPABAAAkAACAABIMAoARAfjOKGwoAAEAACQAAIAAEQH/AMAAEgAASAABAAAowSAPHBKG4oDAgAASAABIAAEADxAc8AEAACQAAIAAEgwCgBEB+M4obCgAAQAAJAAAgAARAf8AwAASAABIAAEAACjBIA8cEobigMCAABIAAEgAAQAPEBzwAQAAJAAAgAASDAKAEQH4zihsKAABAAAkAACAABEB/wDAABIAAEgAAQAAKMEgDxwShuKAwIAAEgAASAABAA8QHPABAAAkAACAABIMAoARAfjOKGwoAAEAACQAAIAAEQH/AMAAEgAASAABAAAowSAPHBKG4oDAgAASAABIAAEADxAc8AEAACQAAIAAEgwCgBEB+M4obCgAAQAAJAAAgAARAf8AwAASAABIAAEAACjBIA8cEobigMCAABIAAEgAAQAPEBzwAQAAJAAAgAASDAKAEQH4zihsKAQLYR0Gg0QqEw22rNzvriOK7X66VSKTvNA6uyigCIj6xqbqgsEGCOgM/na21t/fLLL7/44ouWlpZgMMhc2VDSJAEURe12+9DQ0P379zdv3vz73/++srJy8iL8HwikjACIj5Shh4KBQAYT0Gq1V65c2b1793fffZefn//1118/ffoU9AeTLa7X6xsaGoqKijZv3vyXv/zlf/7nf/73f//3D3/4g0KhYNIMKAsIxCQA4iMmFjgJBIDAHAlgGNbT07N9+/YNGzZs2bIlLy9v+/btW7du/eSTT3799Vev1zvHfOG2RAhwOJzFixf/13/913/8x3/87ne/+8Mf/vDaa6+9/vrrS5cutVqtieQEaYEALQRAfNCCFTIFAllLwG63Nzc319fX19bWPnnyZO/eveXl5RUVFY9ffqRSKYZhqYKDi0TI228jOTnhf7m5eFXVLJY4nejWrRPpc3Kwe/dCOD7LLey4HAwGBwYGrl+//v7773/++efffvvt+vXrlyxZcujQIdB/7GiibLcCxEe2PwFQfyBAHwGTyXT8+HEEQegrIrGccRy7cIEUE8iGDSGbbYYc8KoqJDeXSI/u2hVyu2dIzKpLDofj5s2b3333XWVlpc/nI2wbHx8fHh5GUZRVpoIx2UkAxEd2tjvUGggwQUClUhUXFzNRUvxlmM3Ihg2k/sDKyqa91WBA1q6dSPn227hING1KNl3AcZzH461bt+7/z/YYGxvDKUM1wWDQ5XKxyViwJXsJgPjI3raHmgMBugkIhcLr16/TXUqi+eMtLciCBROqYuXKkE4XI4epYyTYhQtp4XCx2+137tz5/PPP29raoitltVq1Wi1VjkSngTNAgBkCID6Y4QylAIFsJNDe3l5RUcG6miMI+v33rwY/YgoLuRxZtGgizYYNIbOZdbWYalAgEGhpadm3b9+ZM2fUavXUixPfPB6PO308RzGrACczhgCIj4xpSqgIEGAXARzH6+rqmpqa2GUWYc3QELJ06YS2WLQoJJdPMZKqThYuxDs7p1xl35dAIHDixIkdO3aIxWK/3z+dgVqt1uFwTHcVzgMBJgmA+GCSNpQFBLKIAIqijx494vP5bKwzjmP37pGDH+jx4yHKNEy8vZ30y2CFhSH2TJiNQun3+7u7uzdu3Hjy5Em73R51fcoJu90OPpcpROBL6giA+EgdeygZCGQ0gUAgcOvWLaVSydJaUpfRUueTUs9PNyOEHVXSaDSnT58+fPhwZ2dnPAuYFQoFi1YesYMhWJEqAiA+UkUeygUCGU7A6/Vev359bGyMtfXEuVxk4UJi/APNzw+9dFhg5eUTy2tzc/GGBnYajyBIdXX1qlWr7ty5M+uAB1mF+FOSt8ABEKCJAIgPmsBCtkAg2wmMj4+XlpZaLBb2gkBRrKhowvmyYAHe3h7S6ZCVKyPkCKvsxzDMYDAUFxd/+eWXCY0q2e122FKOVU2Z5caA+MjyBwCqDwToImC320tKSsbHx+kqICn5UtXGrl3YiRMTWmTp0tDQUFJKSGImLpfr0aNHO3fuvHXrlm3G8GjRhY6Pj0OQj2gscCZVBEB8pIo8lAsEMpyATqcrLS0lw2uytrbUMKYTyiM3FysvZ5vBJpNpz549BQUFWq12DlFKhUKh0+lkW6XAnqwlAOIja5seKg4E6CUgFovv3r2bBjMcvV50794J2fFy2xe2RVJ3uVyVlZUrV668c+fODCtpZ25O2E9uZj5wlWECID4YBg7FAYFsIdDS0lJZWZkGtcVx7NYtqvjAioqoK29TWAUiVvqxY8cKCwvlEcFIEjGL2GcO1tkmwgzS0ksAxAe9fCF3IJC1BB49esTSCGMRTTI4+CqYKbHhLTsCi3k8nitXrqxZs6axsdHj8URYndBXHMdh5CMhYpCYbgIgPugmDPkDgSwlcPHiRZZGGKM2iNuN7to1MeyxZAny1lvEMbppU2i2mF3UbJJ7HAwGlUrl/v37Dx8+nJRZohaLZbqY68m1HHIDAnESAPERJyhIBgSAQGIEjh49OjIyktg9DKemxjl9GdUDKysj/S+p2kzOaDReuXJl9+7dNTU1Xq83KUicTuecJ4skxQDIBAhEEADxEQEEvgIBIJAEAj6fLz8/n9VBPkKhEMXhMhFkzG5HN22a0B/UsKdJQBJXFkKhMC8v7/LlyxaLJVlTNHAcHx4ehqUucTUAJGKKAIgPpkhDOUAgmwjodLqDBw+yep0t1eFC0Rl4Swu5sQuTy15MJtOVK1dWrVrV1tYWT6z0hJ4mp9OZ9DwTMgASA4EIAiA+IoDAVyAABJJAQCKRHD9+PAkZ0ZQF1eGSkzPFw+L3o/n5r5wv9+6FcJwmK4hsA4FAQ0NDfn7+5cuXzWZz0stCEESr1abBmuek1xwyZDEBEB8sbhwwDQikLYHm5uaSkhL2mk9xuCBr14YMhimmUq/SHOrUZDIdOXJky5YtQqEwEAhMMSNJXxAEcblcyXLiJMkoyCbbCYD4yPYnAOoPBOggcOfOndraWjpyTkKeVIdLbi5eVRWZJ45jFy6Qgx/o3r2hJE38pBbk9Xp7e3u3bt16+fJlWn0ibrdbp9OB+KDCh+OUEwDxkfImAAOAQAYSOH36NI/HY2PFpjpc0N27YwsLgwFZu3ZCf8QUKPOoG47jCoWisLAwPz+/t7eXboeI3+93OBzzsBduBQLJJwDiI/lMIUcgkOUEAoHATz/9pNFo2MiB6lKhzDONNnXKni8rV4Z0uug0cziD4/jTp08//fTTiooKZnbdM778zMFUuAUI0EcAxAd9bCFnIJClBOx2+/fffz/PoJy0sKM6XHJysNOnZwqjPjUx+v33IQSZj1UYhimVyoKCgs2bN88nVnqiNoyPj7OxLRKtBqTPLAIgPjKrPaE2QIAFBMbGxn788UcWGDLVhKkOFySOwQycy0UWLpxwvixYgLe0TM0xgW9Op7OsrGz//v0PHjxIVuiwOItXqVSsXvMcZzUgWWYRAPGRWe0JtQECLCAwODh48eJFFhjCFhNkMtn27dsLCgrUajWKogybZbFYaJ3QynB1oLjMIADiIzPaEWoBBFhEoKen5/79+ywyKEWm4DjucDgqKys///zzZ8+epcQKBEFUKhUsdUkJfCh0BgIgPmaAA5eAABCYC4EXL17U1dXN5c4MugfDsN7e3oMHD/70009yuTxV3X8wGNQlaapsBjUOVCX1BEB8pL4NwAIgkEkEMAyrrKzs6enJpEolWhe/33/u3LktW7Z0dXWldkc3s9lsiAihlmhlID0QoIEAiA8aoEKWQCCLCQSDwbt37zK5moNVsIPBII/H+8c//nH48GE6YqUnWlmdTgdLXRKFBukZIADigwHIUAQQyCICPp/vxo0bo6OjWVTnyaqOjY1duHDhwIEDjY2NbJjjSUQzCwaDkwbC/4EAWwiA+GBLS4AdQCAzCLhcrmvXrplMpsyoTpy1wDCstbV1w4YNJSUlFoslVTM8IqzFcVyj0bDEmAjb4GuWEwDxkeUPAFQfCCSZgM1mu3r1avbE88YwzGw2X7x4ccuWLQKBIMk055ddMBhkaZzZ+dUL7s4AAiA+MqARoQpAgEUEjEbj1atXs2SeQSAQqK6u3rt376+//srCeZ0ej2dsbIxFDweYAgQmCYD4mCQB/wcCQCAZBBQKxa1bt2jaHT4ZBiYtD7PZ/O233+7fv39wcJD50GHxVMNisbhcrnhSQhogwDABEB8MA4figECGE+ju7n706FFmzzPweDwNDQ3EDA82Ry7X6XRutzvDHzioXnoSAPGRnu0GVgMBthKoqampr69nq3XztQvHcYlE8uOPPx47doxtMzwi6objuMFgYOeQTISp8DULCYD4yMJGhyoDARoJ3Lx5M1MjjAUCgXv37q1fv76mpob97gwMw/R6PYgPGp91yHoeBEB8zAMe3AoEgEAUgRMnTmRehDFih5RDhw7t27cvXaKVIwjicDgy2/8V9fTBibQhAOIjbZoKDAUC7CeAouihQ4fSpXuOk6fD4bh58+aePXseP348Pj4e510pT+b1evV6PYiPlDcEGBCTAIiPmFjgJBAAAnMhYLfbDx48mEY99KyVHBgYyMvLKy4uHh0dTa+O3Ov1Op3OWSsICYBASgiA+EgJdiiUXgI4jqMoGgwG/X6/z+fz+/3BYBBBEBRFMQxLry6EXlLJzn14eLigoCAz5hnYbLbbt2+vXbu2rq6ODbHSE20ri8ViNBoTvQvSAwFmCID4YIYzlMIEgUAgMD4+bjabR0dHh4eHpVIp7+VHKBRKpVKZTDY8PKxSqUZHR/V6vdlsttls4+PjHo8nEAhkRn/JBOUZy+jt7T19+vSMSdLgYjAYbGtrO3DgwJkzZ7RabRpYHMtEp9OZJaHeYtUezrGdAIgPtrcQ2DczAQRB7Ha7VqsdHBwUiUR8Pp/L5fbP9uFwOFwul8fj8fl8gUAgEonEYvHAwMDQ0JBGozEYDDabze12B4NBGCaZmX/E1YqKivLy8oiT6fXV5XIVFxfn5eVxOBw2x/CYlero6CiIj1kpQYJUEQDxkSryUG7CBHAcRxAkEAh4PB6TyTQyMiISiWaTGfO9zuFwhEKhTCZTKpWjo6Mmk8nhcHg8Hr/fHwgEqN6chOuTiTdcvny5s7MzTWvm9/v5fP7WrVuLiooyIDaXzWYD6Zymj2I2mA3iIxtaOY3riGGY1+u12+0Gg0GtVsvlcpFIFM/YxnxFx2z383g8kUgklUrlcvnw8LBarR4dHTUYDBaLxW63j4+Pe73eYDCYjnMF5vy4YBhWWFgok8nmnEMKb9RqtWfOnPn2229bW1szIDY8hmFDQ0PgTEzhEwVFz0wAxMfMfOBqCgjgOE6MbSiVSolEIhQKeTweh8OZTQ+k/jrVmyMUCklvjlKp1Gq1RqPRbrd7PB4EQVKAlf4i3W73sWPHLBYL/UUlswQcx58/f75+/fo7d+7YbLZkZp26vHAct1qtqSsfSgYCsxAA8TELILhMNwEMw4hlKU6nU6fTyeVyHo+Xeh1BswUcDkcsFstkMpVKNTY2ZjabnU6n1+uN8Oak17C50WhMr6UuOI6Pjo4WFRV99tlnYrGY7kedyfxNJtPw8DCTJUJZQCAhAiA+EsIFiZNDIBgMulwui8Wi0+mUSuXAwACfz6e5u0+D7DkcDp/PF4lEAwMDcrlcqVSq1eqxsTGj0WixWBwOh8vl8vl8rJ0Gq1Qqi4uLk/OI0J+Ly+WqqKjYt2/fzZs3HQ4H/QUyWoLVak3r2bKMwoLCUkEAxEcqqGdlmQiCOJ3OsbExmUwmEokEAgEbpm6kgSTp7ye9OQKBgPTmRMyB9Xq9Kffm8Hi869evp8XTPTY2tm/fvvz8fKVSmXJudBATiURer5eOnCFPIJAUAiA+koIRMplCgIjxFQgEvF6v1WpVq9USiSQtJm2khRaZwUgejycWixUKhUql0ul0FotlfHycCLNGrs2hL8xaS0vL06dPpzwK7Pvicrnq6+s3btx47969jJQdoVAIx/G0m3nDvicFLKKXAIgPevlmT+44jvv9fqfTaTQaNRqNQqEQi8UwtjGDUGDsEuHNIQKZKBSKkZERjUaj0+mMRqPVanU4HG632+fzIQgynykmOI5XV1e3tray+ZkXCoXHjx8/duyYWCzO4IVIwWBQKpWyuSHANiAA4gOegXkR8Pv9FotFpVJJpVKhUMjn82GEgzFVMc+COBwOGWaN8OZIJBKZTDYyMkKdAxtnJ40gyIMHD1g7bdPv95eWlm7cuLGhoSHjQ2+hKJp5s1jm9Z6Cm9lHAMQH+9qErRZhGIYgiN/vd7lcBoNhaGhIIBDMs/+D29OCAI/Hk0gkCoVCrVbr9Xqr1UpMfSXX5qAo6vV6b9y4odFo2Pb8oig6ODi4f//+ffv2GQwGtplHhz06nS59o8LTAQTyZCEBEB8sbBQWmYSiqMfjsVqter1+ZGREJpMJBAIY20gLxUC3kVwuVyAQiMXiwcHBoaEhiURSXFwsEAhMJpPVanU6nW632+/3p3ZehdFoLCkp+eabb549exYMBln006LTFIfDkT2VpRMk5E0jARAfNMJN06wxDBsfH9fr9QqFgliWki4xvujubiH/GQg0NTUdPny4qamJumkO4c0h4sBS58D6/f44vTnz+RHx+fy8vLzz58+bTCYGipuPqUm8F8MwhUIBS12SiBSyooMAiA86qKZNnuTW8z6fz2azabXagYEBGNiYoYuFS9MRaGhoOHToUFtb23QJIs5zOByBQCCVSiM28yPW5lA3zUl0GiwR3PP69esbN25sbW1N9Pa0+fVOYyiO4y6XK9tqPQ0MOM1eAiA+2Ns2NFmG4zi59bxWqx0eHpZIJNkQVDSi84OvySXw7NmzgoKCzs7OeWZLeHOIqa9DQ0MqlUqr1er1epPJZLPZiG3iA4HAdLuW4Dje1NSUn59//vz57Jz3EAgERkdHs2ekh6b3JGRLNwEQH3QTZkv+gUDAarVqNJqBgYH4t56fZ0cCt2cPgbt37/7888+9vb10VJkMs8bn8wUvI62JxWKpVBoxB1av1x88eHDHjh08Hi+1c01S+LMPBoMZv5wnhXih6GQRAPGRLJIsyodYlkJuPa9UKoVCIThT6OgUIU+SwOXLl0+fPk1+Zfigq6vr2rVrK1eu3LNnT09Pz8DAwPDwMHUzP5/PR4ZZQ1E0gwcGnE7n6OgouF1Y9EYGU2IRAPERi0oanou59TwIDoa7wGwurrCwsKSkhHkCfX19T5482bFjxxdffHHjxo2+vr6YNvB4PKFQKJVKZTLZ8PCwSqUaHR3V6/Vms9lms42Pj3u93kAgkAGixOfzuVyuNHyHgcnZRQDERxq3N4ZhbrfbaDQS8zYEAgEsS4nZ8cBJBgjs37+/rKyMgYIiijhz5szy5cuLioqam5unUx4Rt5BfI7w5IpGI8OZEzIFl7U5+MV9eWq3WZDLFvAQngQB7CID4YE9bzGIJiqLBYNDn85Hbs8EsUbIXgYOUE9i2bduzZ88YM6O3t7e6unrbtm1r1qx59OgR3eVyOByRSDQ4OKhUKkdHR00mk8Ph8Hq9ZJg1BEFY4s1xuVyBQGCWtwlcBgKpJgDiI9UtMGP55NbzY2NjsPU83R0M5D9nAh0dHZs3b25sbJxzDgnd2NnZ+fPPP2/cuPHHH39sbm5O6N7kJubxeCKRiAhkMjw8rFarR0dHDQaD2Wy22+0ul8vr9QaDQSa9OUqlEsTHjK9VuMgKAiA+WNEMVCOCwaDD4RgdHSW2nufz+bA9W3I7DMgt6QRqa2vz8vK6urqSnnN0hk+ePFmxYsWWLVsqKioS9bNE50bHGao3hwizRsSBjZgDS9N6HJvNBrNNqW9UOGYnARAfqWwXHMcRBCGWpRDbs4nFYpglSkd/AHnSSqCsrGzHjh20FtHf39/a2nrq1Klly5YVFRWxU3YkSoDL5YpEIrlcHrGZH9Wbg2FY/GLC7/crlcr406fy9QdlZzcBEB9Mtz+O4z6fz+FwwNbzib6pIT1rCVy6dOnIkSP0mdfT03Pz5s3PPvts586djx8/pq8gNuTM4XD4fL5IJBoYGJDL5UqlUq1Wj42NGY1Gi8XicDiIXf1iToMNBoMw25TpdzqUNycCID7mhC3xm3w+n8lkGhkZkUgkQqEQlqWw4S0PNiSLwNGjRy9cuJCs3CLy6evry8/PX7ly5c2bNzs6OiKuZs9X0psjeBlmjVibEzEHViaT6XS6xN9PcAcQYJoAiI/kE8cwLBgM+v1+cns2Pp+fPa9IqGkWEvjqq6/u3buX9Ip3dXXdv39/9erVeXl5DQ0NSc8/8zKsq6vr7u7m8XgSiUQul1M38yM2zSEirRELc8A7k/y3P+QYNwEQH3GjmjEhgiBut9tqtep0upGRkcHBQYFAkHmvNqgREIgm0NXVtW3bturq6uhL8znz4sWL/Pz8TZs2XbhwgZmprPOxlg339vb2lpeX9/T0xDSG8OaIxeKBgQGFQqFUKjUajU6nMxqNVqvV4XC43W6fz4cgCIiSGV/2cDE5BEB8zJ0jiqJOp1On08nlcrFYDDG+Yr7y4GTGE2hqasrLy0uiQ6Svr+/q1avvvvtufn7+8+fPMx5gsirY19dXV1eX6FRcwptDbpojEomIURPqHFifz8fkauG5v5ThzvQhAOIjrrYitp4PBALE1vMajUYqlcKylGS9NCGftCZQXV29ffv2pFShr6+voaEhPz9/xYoVd+7cSUqe2ZNJZ2fn06dP6asv4c2J2MyP9OaQYdZg4CSuTiXrE4H4mPYRwHHc7/c7nU6TyaTVaoeGhiQSCYTcoO/VBjmnKYEHDx58++238ze+o6Pj7Nmz69atO3DgQH19/fwzzLYcWltbX7x4wXCtuVyuQCAgApkoFIqRkRGtVqvT6Uwmk9VqdTqdbrfb7/fTFNRk2tc3XGA9ARAfkU3k9/utVqtarR4YGBAKhRDji+F3GRSXdgRKS0sLCwvnaXZLS0teXt6GDRuePHnS3d09z9yy8/ba2trW1laW1J3D4fB4vGhvDnUOrN/vB29OZA+UNd+zWnwQW8/7/X6Xy0VszwazRFny5gIz0ojAuXPnLl68OGeD29vbr1y58t577+Xn57e3t885H7ixvr4+7WbmcjgcgUAglUojNvMjvDnBYBC8OZmqRrJOfKAo6vF4bDabXq9XqVQymUwoFMLsDXhxA4G5Eejt7T158uStW7fmdvvjx4937ty5devW27dvJzpTcm4lZupdvb29NTU1vb29mVFBwpsjkUgGBweHhoZUKpVWq9Xr9SaTyWazOZ1Oj8fj9/tRFM3Uvjnj65UV4gPDMJfLZTAYhoaGYFlKZryboBYsIdDV1fX9999XVlYmak9XV9ePP/747rvvFhcXs8dZkGgt2JO+t7e3oaEh4wUcl8uN8OZIpdKIObCwr15aCJdMEx/EshRi63lie7bBwUHYep49r0iwJMMItLe3HzlypK6uLv569fb2VlVVbd26dd26dbW1tfHfCClnINDV1dXY2Jjx4mMGAtRLhDdncHAwYjM/n89HhFkDb07KBUqGiI9AIDA+Pm42m8fGxoaHh6VSKQgO6k8RjoEATQRaWloOHz4c/yKLpqamY8eOrV279sSJE21tbTRZlYXZtre3QxDYWdudx+MJhUKpVCqTyYaHh1Uq1ejoqMFgMJvNNpttfHzc4/EEAgGYBsuANElj8REMBu12u0ajGRwcFIlEsCxl1h8eJAACSSfQ0NBw+PDhOP0mlZWVH3/88a5du+rr6zNmdkLSkc4tw9bW1qamprndm+V3kZvmEGtziE1zBgYGIubAxtzJj4FOOlOLSA/xQd163mw2j4yMiESiLP/BQPWBABsI1NbWHj58eNbwps3NzT/88MOiRYtOnz49XfxvNlQnfW1obGwE8UF383G5XJFIFLGZn9fr9fv9Ed6cTFUMSawXe8UHhmFer9dutxsMBrVaLZfLRSIRLEuh+9cF+QOBhAg8fPjwhx9+mCEyR19f37Vr17744os9e/ZUVVUllDkkjp9AY2MjLFSOH1dyU/J4PJFIJJVK5XK5UqlUq9WkN8dut4+Pj3u93mAwCN4cqnZhl/jAcdzr9ZpMJqVSCVvPJ/fnAbkBAToIlJaWnjp1arp5js3Nzbt37162bNm1a9c6OzvpMADyJAjU1tamXZCPzG47qjdHKBQS3pzoObBZG/s1leKDuvU8sT0bzBLN7F8j1C7zCJw+ffrSpUvR9erq6iorK1u7du3OnTtndcpE3w5nEiLQ19f34sWL6SRgQllBYuYJEN4cuVxO3cwv2puTYZvmMC0+EARxuVwWi4XYen5gYIDP5zPf2FAiEAACSSFQUFDwz3/+MyKrZ8+e7dmzZ+PGjVeuXIE/xyPg0PG1t7f36dOnMIeXDrapypPD4fD5fJFINDAwQHpzxsbGDAaDxWKx2+0ul8vn86XvNFgmxAeCIA6HY2xsjJi3IRAIYHu2VD3QUC4QSC6BXbt2PXnyhJrn1atXV6xYcfz48aamJvhbnEqGvuPu7m5YZ0sfXlblTHpzBAIB1ZujVCpHR0dNJpPD4fB6veyP/Zpk8UFuPe/1eont2SQSCcwSZdWzC8YAgWQR6Ovr++KLL4gdaPv6+mpra7/66qu//vWvECs9WYTjzKeurq6mpibOxJAsSwjweDyJRCKXy6mb+UV4czAMS5U3Jwnig9x63mg0arVahUIhFothbCNLnm+oZjYTaH4ka+QAACAASURBVGxszMvLa2tr6+zs/OWXXzZt2lRQUAALPpl/JGpra2dYcMS8PVAiawkQ3hyxWDwwMKBQKJRKpUaj0el0RqPRarU6HA632+3z+RAEoVuUzF18+Hw+i8WiUqmkUimx9TyMcLD2gQPDgAAdBJ48ebJt27aqqqq///3v69ate/jwIcTwoIPzrHk+ePAA5tbMSgkSzECA8OYQYdYIb45EIpHJZNQ5sD6fL4mrheMSH9St54nt2WDr+RlaES4BgWwgUFNT88EHH/z7v//7n//854KCApjekapG7+vre/78eapKh3KzjQCfz5dKpUNDQ2q1Wq/XW61WYuorEWkt/k1zZhcfOI57PB4y9gafz4cRjmx72qC+QCCaQFFR0W9/+9t/+Zd/+dOf/rRr164jR46cPHny119/vXfvXnV1NQS8iiZG05murq7y8nKaModsgUA8BIid/CQSCRH+1WAwuN3umR03s4uPUChETCNFECQQCPj9fo/HY7fb9Xq9SqUaHBwUCAQgR+JpHkgDBDKJQHl5eU5Ozh//+Mfi4uLHjx9fvHjxp59+2r9//8aNG1esWLFkyZIPPvggLy+voKDg3Llz5eXlIEdoav2urq6WlhaaModsgUCcBLhcrlwuNxgMHo8nGAzOutwmLvFBDYka85gIhW6z2YjoHYODg2KxWCgUCgQCHo/H5XJBncTZfpAMCKQLgb6+vsLCwoqKipgGd3R0lJeXX7p0qaCgYMuWLStXrly8ePGyZcs+/fTTPXv2HD9+/NKlSw8fPnz27Fl9fX1TU1NbWxtMmYxJctaTBMNZk0ECIJBcAlwuVyAQSCQSlUplt9tnVRsR4iE54iMi01AohGGY3+93u912u91sNuv1eo1Go1QqZTKZRCIB301yHwLIDQgwT6Czs/PkyZPxj2e0tbXV1NSUlZVduXKluLj4yJEjX7387Nq1a+fOncTxoUOHioqKLl++fPfu3erq6paWFphKMmvLNjU1QXixWSlBgmQREAgEcrlcq9WazWa32z3nKah0iY9oORLhuyE3jVOpVDKZTCgUwuhIsh4OyAcIMECgpaXl5MmT8xEH3d3d7e3tTU1N9fX11dXVjx49unLlyokTJ/bt2/fZZ599+OGHixcv/uCDD7Zs2XLgwIFz5849ePCgubmZgaqlURG9vb0VFRUwaJRGTZampopEIrVa7XA4/H5/UhbiMic+ouVIxBlyG1tiNolMJgPfTZo+pmB2NhB4/vz52bNnaa1pR0cHMZvk6NGj27dv//DDD5csWbJ8+fL169d//fXXP/zwAzGb5NmzZ3V1dYTvJttWnPb19bW2ts5HAtLagpB5mhIgg7vLZDKDweDz+SL66/l/ZZH4iK4MhmGBQMDtdjscjmjfDUx0TdPHGszODAJPnz4tLS1luC4dHR21tbVlZWVXr149derUkSNH9u7du3v37h07duzevXvXy8+hQ4dOnDhx8eLFu3fvVlVVZfZkzM7OzpqaGhAfDD+HmVocl8uVSqUjIyN6vd7hcAQCgeh+OVlnWC0+oiuJ4zgRdCQYDPr9fq/X63A4jEajWq2Wy+Xgu8nUnwTUi4UEHjx4UFZWlnLDenp6CN/N8+fPq6urKyoqSkpKfv7552+//fbzzz8nJrouX778888/P3DgwNmzZ8vKyjJJjnR3d8OmwSl/CNPdAGKhitFo9Hq9wWBwztM4orvsGc6kmfiYoSbEJQzDfD6f3W43GAzEbBKxWCwSiWDdTbr/PMB+thG4c+dOxJZybLOQsKe7u/vx48dXrlz54Ycftm3btmbNmiVLlixdunT9+vV79uw5evTo+fPny8vLCd9NY2NjW1tbV1dXuowlvHjxorq6mp3kwSrWEiAWqkilUmIaBzNqI6L7zjTxEVE9Yt0N6buxWCx6vV6r1SqVSrlcLpFIwHfD2p8HGMZmAr29vdevX6+rq2OzkdPZ1tXVVVtb++DBg9LS0lOnTh09enTv3r2Ey2bXrl27d+/+6quvDh48WFhYePHixdu3b1dVVTU3N7NTjrS//ExXUzgPBKgEyIUqFovF4/GkRHOQfXTmiw+yquRBhO/G5/MRvhuNRiOXy0UiEay7oT6vcAwEogl0d3eXlJRkzNoTwnfT3Nz8/PnzmpqaJ0+e/Prrr0VFRYTv5qOPPlq8ePHSpUs3b9783Xff/fLLL/fv33/x4gUb5MizZ88aGxujGwjOAAGCAIfDEYvFGo0miQtVyM50PgfZKD5m5YXjOKFIDAaDWq0m1t0Qvhs+nw8x0+BXDQQ6OztLSkpaW1uzBEVXV1dFRcXVq1ePHz/+5Zdffvzxx4TvZsOGDbt27fr+++/Pnz9fVlZWVVVVV1dH+G46OzsZUCdtbW0Q5CNLHsI4q0kuVFEoFEajkY6FKrP2ofEkAPERD6VwgPlAIODxeBwOh8ViMRgMWq12ZGRELpdLpVKBQMDlcuN8MiAZEMgAAm1tbSUlJdk81bGrq6u+vp7w3Zw+ffro0aP79u376quvduzYQfhudu7ceeDAgcLCwvPnz9++ffvp06eNjY1JlyOVlZWwk3AG/KDmXwUej0csVDEYDE6nk9aFKnH1mrMlAvExG6Fprsf03ZhMJo1Go1AowHcz/98S5MBmAs3NzSUlJdkWVGPmFunp6eno6Ghubm5oaKipqamoqLh27Rrhu8nLy1uzZs277767bNmyzz777Jtvvjl9+vTdu3cbGhpmznPWqxnj+Zq1ppAgJgEej6dQKEwmE5MLVabpFRM7DeIjMV7xpyZ9N+RKYIlEAr6bmL8fOJl2BBoaGq5duwZ/cyfUcL29vU+fPr169erPP/+8c+fOjz/++L333nv//fc/+eST3bt3FxQUnDlz5v79+1VVVbW1tY2Nja2trS9evDh79uxPP/1UXl7e0NDQ0dFBHTtpb29PiwVHCVGCxDMTIBeqaDQap9OZ2kmj8XeI0SlBfEQzoesMjuPBYJDquxkdHSV9NxCkZOafHFxlFYGnT5/eunWL2hGyyrx0Maanp6e+vr68vPzGjRu//PLL999/v3///p0vP3l5eWvXrl28ePF//ud//u53v/v973+/aNGiTz/99PDhw9euXauvr+/t7e3s7ISRj3Rp6/nYyeFwhEKhQqEYHR21Wq1erzd9NQfZv4L4IFGk4CDad+N0Ok0mk1arVSgUYrEYppLM5xcL99JHgCURxuirYKpy7u3tbW5u/vHHH//4xz/+5je/+e1vf/tv//Zv//fl519ffn7zm9/867/+63//93+vWrXq66+/fvr0aapMhXLpJsDhcCQSiVardTqdydpRJQX93DRFgviYBgw7TuM47vf7nU6n0WgkZpOA74buHzzkHw+BW7duPX78OJ6UkCZRAn19fR0dHY2NjcTEkfLy8tu3b5eWll66dOnMmTMnT548fvz4gQMH9uzZ849//AMijCWKl83pyYUqQ0NDJpPJ7/ezoyOixQoQH7RgpS9T0nfjdDqtVqvBYCB8NwqFQiqVCoVCGCxh88slY2y7dOlSbW1txlQHKgIEUkiAy+UODAyoVCpioUowGKSvB2FPziA+2NMWc7RkBt/N0NAQ+G5S+E7J4KJPnTrV1NTE8gpyOzqsmzYhOTkz/Au88YZrxQrD3r2Dd+5wurpYXiMwL5MI8Hi8oaEhs9ns8/kY21Fljt0MDbeB+KABKsuyJH035GwS8N1k0iuM+bp0d3efPHmyvb2d+aITKjEe8UHVJb433xw5eZLT2ZlQKZAYCMRJgMfjCYVCqVSq1WrHx8dxHGdZX8GoOSA+GMXNksII343X66X6blQqlUKhGBgYAN9NnK+SrE3W1NRUXFzM/nW2iYoPQog4V68WwVZtWftwJ7viHA5HJBINDQ2NjY0RC1WyXHOQnSCIDxJFVh9QfTeBQMDn842PjxMjJUNDQxKJBKaSJPullMb5VVdXnz17lv0VmCI+cnM9773nWrYs4p/vnXeogx/EsWvZMnFFBfsrCBaymYBEIhkdHXW5XIFAAEXRrO5gYlUexEcsKnAuigARYN7pdJrNZq1WSygSkUgkFAr5fD6Px4Pd+Nj8HkyubURM8eTmSUduVPHhe+styZMnMUvhNzWpioq8U1WIdfNmbltbzPRwEghEE6AuVDGbzVkyaTSqo0jgBIiPBGBBUioB8N1Ev4Cy5ExJSUl5eTn7Kxun+CAqwm9qslFnp+bmKs+dY38dwcLUEuDxeMRCFaPROD4+jiAI9SUJxzMQAPExAxy4lDABDMNQFA0Gg6Tvxmw2j46ODg8Pg+8mtW/JJJZ++vTpmpqaJGZIU1YJiY/+/n7B8+fjq1aRXhj7+vUw+EFT06R7tnw+f3h42GKxZOdClYQ7hlg3gPiIRQXO0UYgEAiMj48TimRoaEgqlYLvJr1exD09PSdPnkyLqN6Jio/+/v6hK1eQ3FxCf/jeeUdcWZlerQPW0kGAw+EQC1UGBgaIaRwwaXT+XQSIj/kzhBzmTgDHcQRBvF7v+Pi41Wo1Go2jo6MqlWpoaGhgYEAkEvF4PDreJpDnnAm0tbWdOHGiu7t7zjkwduMcxIewvt79/vvk4If8+nXGrIWC2EaAulDFZrP5fD7QHHN/10fdCeIjCgmcSDWBCN+Ny+WyWCyE70YqlYIcSe07urGxsbi4OLU2xFn6HMQHt73dtnEjKT5UJ0/GWRYkyxgCHA5nYGBgbGyMXKgCmoOOPgHEBx1UIU8aCRATXUnfzfDwMPhumHzv19TUXLp0ickS51zWXMTH1KCopPiQPnjg/8tfJkRJHHNReS0tjnXrXomYEyf6+/rmXBG4kVYCxEIVsVisVCotFksgEKDx/QVZTxIA8TFJYn7/x8fHkUWLyHcNkpOD7t49vyzh7ngJUH03NpvNaDSOjY0RvpvBwUHw3ST3xf3o0aNbt24lN0+ackui+Ojv6xs7dIj8gTtXr+bPGF1eee4cOXfEtmkTTFylqYnnky2PxxscHFSr1SaTyeVywUKVeF+4SUoH4iNJIEdGkL/9jXw3ITk5IbU6SVlDNnMhENN3MzY2RoyUgO9mzm/tu3fvPnz4cM63M3nj/MXHyKlTpMGCFy+cq1eTv3FyUIRMQB4I6uvHV6wgUvr/8hfpgwfkJThIOQE+n69UKq1Wq8/nQxAEw7C5vF/gnnkTAPExb4QeD1ZURP6VQ7xxsF9+mXe+kAG9BILBoMvlIlcCg+8mnl6hr6/v5s2bz549iydxytPMQXwIXrxwL1s2oTBycwenjvEoSkuDb7xBXHUvXSqsq4tRx6ljJGOHDoHDJQYlBk+RC1XGxsbcbjdM4KD3xRp37iA+4kYVnRDH8adPkSVLJl5V5OaZ77yDu93RyeEMywkgCELElbfZbCaTaWxsTK1WDw0Nge+G7Cl6enquXr3a2NhInmHzwRzEh+zGDfIPCff77wvr66kV5PT0GHftIn/vMYWF5MkT31tvEWmcq1cLXryg5gDHzBDgcDhisXh4eFin08FCFXa+eEF8zLFdcLkc2bCBfA2FDz7+GG9rQ/fuxR4/nmOmcBvLCET4btxut9VqHRsbUyqV2bnupqurq6SkpLW1lZkuZJ6lJCo+qOmRnBzD7t39PT0RNkgqK72Ts7uiQ7ZT1UngjTdkN25E3A5faSVALFTR6XRutxt2VGHZ2zTSHBAfkURm/+50oj/8MEV2LFqEPXo0cePo6Ow5QIpMIYAgCLkSWKlUDgwMiMVicr+bzNuNr729vaSkpL29ndYuJFmZU8VEtFCILKW3V3XiBDnsEXjjjYG7dyPT9Pf39/WFk00Oc0YIFPn166RfxrB3LydKu8TIEE7NgwCXyxUIBMRCFavVCvu3pdGbFcRHIo2FYVh5OULdgGrhQuzy5ZDXm0gukDaTCaAo6vP5XC4X1XczPDw8ODgoFovTfaJrc3Pz1atXu7q65tFfMHdr/OKD295u2LOHVB7hYY/ppQN1GS11Pin1/LQzQpirfSaXxOfzBwcHNRoNsVAFNEc6vlJBfMTbarhYPGU9y5/+hB4/HrJa470f0mUrARzHURRFECQQCPj9fsJ3o9PpiJESPp+fRhsCNzY2lpaW9qTJH/Szig9uW5ukvFz37be+N98kBzOQnJzxVasEz5/P0HsP3L0bmJx5at62jdPZ2d/fP1JcPCFfcnOHrlyZ4Xa4NDcCAoFgZGTEZrP5/X4EQWDqaFq/U0F8xNF8Nht65Aj13RSO4TEyEsedkAQIzE4AQRC3222xWIjZJGz23VRXV9+8ebO3t3dunQfDd1HFB/X3O/Ox86OPZlYe4Vr09Oi/+YbIJ/jGG/Lr14V1de6lS4kzpBxhuL4ZVhy5o8rg4KBOp/N4PKA2Zn+bpE8KEB8zthWKYnfuINS/itauxbncGe+Bi0BgvgRI343dbjeZTDqdTq1Wk76bFA6WPH78+G7MmRCs7PcSFh+5ucZdu3jxTaelqg3bpk2GffsI5eFdtEgC29HN43mgLlSx2+1+vx80x3xfKKy8H8THtM2Cc7kIZX9tZNky/NmzEI5PewNcAAK0EYjw3Xg8HpvNptPpRkZGBgYG+Hz+PN72Cdx67969dIkw1t/fH7/4CObmmvPypI8fJxSTgxrGdGI0JTd3JE02vkmg1RlJyuVyBwcH9Xo9LFSh7S3CroxBfMRqD7MZ/e67ibdJTg7y5pvYjRshvz9WUjgHBFhBAEVRj8djtVrJ2STEuhuBQMDj8ZK17qa0tLSqqoqRzigJhUwRH7m5nvfecy1bRv4zbd+u379f88MP0rIyzpym0HI7OiybN796UeTkQCT1+JuNWKgikUiIaRwQ3ZwV7xEGjQDxMRU2gmDXriELF068UF57DSsqCjkcUxPBNyCQBgRQFPX7/S6Xy263m81mnU6n0WiGh4dlMplYLJ6b7+bs2bMNDQ3xdzCpTUkVH7MvtZ2DrX196p9+oooP/TffRIcGmUPGGXwLn8+XyWQajcZsNrvdbliokgavEnpMBPHxiivW24t8+CH5KkH37w9pta8uwxEQSHMCMX03er1epVINDg4KBIKZ+7y+vr7i4uJ0iTAW4XahQ3xIHz8mg5kS7w0ILDbdIyQUCtVqtd1uJ3ZUgWkcaf4uSYL5ID5eQtTr0T17SNmBbNyIi8VJoAtZAIG0IkD4bsjZJERsEqFQSPhuOjo6iouL0yXIB93ig9vWZtu0iXhp+N55x//nPxPHzo8+4jc3T9cHZ8l5cqGKTCbT6/VerxfURlq9CZgwNuvFh9+PXb6MTC7ZR1atwl+8YAI8lAEE0oEA1XcjkUhu3bqlUqmovhs296Y0ul2ocU5fRvVQnTxJ/vUSc88XNoNKlm1cLlcikSiVSr1eDwtV0uH3nUobs1p84E1NyPLlE6+Md9/FyspCCJLK1oCygQCLCQwPDzc2Nkb4brxer91uNxgMKpVKJpMJBAL2xEyjT3xQHS5EVA9+c7Pzo4+Ilwk17Gmy+nU258PhcORyucFg8Hg8wWAQpnGw+EfMItOyVHzgGg2yZcuE7FiwADt3LgT70LLosQRT2Eigr6+Px+PNahmGYV6v12az6fX6kZGRCN9NstbdxNMZ0yQ+qA4Xqs5QlJaSG7tk9rIXckcVlUplt9tBbcz6o4AE0QSyT3x4vdiZM8hrrxHKAz18OGQwRHOBM0AACEQQqKurG5lTYF8Mw4i48sS6G71er9FolEqlTCaTSCRzW3eTMvFBdbjk5FA9LJzOTvO2bRN/0uTkqE6cSChqSDw1Sm0agUAgl8u1Wi2xUAXDsIgnBL4CgfgJZJf4wGtrkfffn3g7bNmCy2Txk4KUQCCbCeA4/uTJE5PJlBQI0/lu1Gq1TCYTCoVJ8d3QMfJBdbiMr1ghqK+nCgLq1YwJdSoSidRqtcPhgB1VkvLwQyYEgWwRH/jwMDI5NR3529/wjg54AoAAEIifgM/ne/jwocfjif+W+aQkfDd2u51YCUzEJiHX3XC53HjUSdLFB9XhguTmKs+doyqP8HFf39ihQ+Tgh2XzZm5HR2Qadn/ncDh8Pl8kEhHTOLywZfd8nmO4d3oCWSA+XC7s5MmJ3Sbffx9/8iQEo4XTPxBwBQjEJOBwOB4+fJjCkXYMwwKBgNvtdjgcZrNZr9drtVqlUimXyyUSScyJrkkWH1MdLtZNm2IKC0F9/fiKFRP6I6ZAYaX44HK5Uql0ZGREr9c7HI5AIBDzMYCTQCBZBDJafOA4XlGBLF4cfhH8+c9YSQmESE/WcwP5ZBsBg8FQXV3NqlrjOI5hGIIgwWDQ7/cT626MRqNarZbL5UKhkNfZaZ0c75x/kDGqS4U6zzRaS1D3fHEvXSqsq4tOw5IzXC5XLpcbjUav1xsMBlMoLln1aIExDBDIWPGBy+XIhg1h2ZGbi/74Y8hmY4BmhhThdMKS4wxpyuRVY3h4uLOzM3n5MZET7vEEd+4kBiEC77yjev5cIpEQvhs+nx+n74ZQCVMcLjk5uu++myGMekRi465dnJ4e9qgNgUAgkUiIeKOwUIWJBxHKiEUgE8WH04n+8APxxkG//jqkVseqOA3ncBwrLERWrcLu3w+haMwC8BcvkLfeQg8eDCVp4l7MUiZOGgzY+fPY+fMJLOcxm9GCAuStt/A5dDM4jtfXo1u2hIzGmayCa+lJQPTyk2a2e73o7t3EqwBZtCgkl1N9NxaLJR7fTVg0THW4xDOYMXD3bmAydGHwjTcUpaUpFB8cDkcoFBILVSwWi8fjgRGONHuSM9HczBIfGIY9eIC88074dbNuHS4QMNpkej2yejWSk4PdvBm7XBRFjx9HcnLCu8bMuEcu3tuLFRfH/w/v7Y1RolyOLFpEvHNjXI15avJljW7aFLLbYyaZ9qRaPbEzzrp1r/QHjoeczpDVmsA/CLgyLeKUXcBxvL+/X6lUpswC2gqO8N34fD6Hw2E0GjUajVwuF4lE8cxsTaGwmLlokUik0WhgoQptjw9kPHcCmSM+cLEY+dvfwrLjgw/w2toQjs+dypzuDMdLzc1Fli4NTRcLYVKd4BUVM5eAlZVN/LmWkxPPQTg2a/RnDuIjFMJFIuTtt8MS6tq1hBkODiJLlxLKb0J/TKqZeGpBpMF+/jm6KnAmtQRQFO3s7DRm5ZgWjuOEIjEYDMRsErFYLBKJBAJBor6bmYXC/K+SC1UUCoXRaPT5fKl9bKB0IDADgYwQHzYbevhwuOt6+23sn/8MBYMzVDj+S9i5c+E833wzrk3m/H50//7wqMbx4zP5XHJykA8/DOn1s5ih0eBtba/+NTQgn3wSFgSFha9OUhKENJrQ0FB4pOT+/RA5TT1afLjdWEnJLAMqhYXhkPOvv47u3z9zyrDCi/rgPT3h4ZaXI09h/eHzoceOIWvWxPXvrbfCdQTxEUU15ScCgUBra+v4+HjKLWGDAYTvxuPxOBwO0nczMjIil8ulUmnMdTfzFxYz5MDj8YiFKgaDwel0BpP0AmQDarAhgwmkufhAUez2beTNN5HXX8dOnQqP8CfrY7NNzFfNycHOnp12DMDvx3t7w4KgoiLc6b7+Onbz5hR9IBBMaJFJdYIsX44VFsbu16nSgVqRkZHwiMLbb+NSKfU09Rjv6gpLn927Q+S6/GjxYbUik9tPEMMM8/nvdCoBb2tD3nwz7HtKcKMc7OefQXxQ25Q9x16vt7W11Q0esWmaJMJ34/V6Sd+NQqGgyXfD4/EUCoXJZCJ2VIFpHNM0DpxmKYE0Fh84l4usWhXucb/7LqTTJRcw3tkZ9qGsXx/u9T/+OGSxxM5/tu6cVAO4VEq4M2bo78nEEWWFlU1OTngup8sVcYn8mpD4QPfuja1+4ptoQri3XomPQAC7fx8rLp6YeoLj4Smuibu9QHyQrcm2A6fT2dbW5p9xohLbbGaVPaTvhpxNIpFIEvXdEDuqSKVSjUbjdDpBbbCqicGYRAmkp/gwGgkfB7Jp0wyDAYmyeJV+cmYodu8eun07kpuLNzW9uko9IsRHbi7ywQeRnoUlS14NReA4dvZsWHZ8+CF28mR0x09052EVRTpNyFImp01MO4/1ZcqExAfe1UVmP4eDSJVAWhhz6kncBURmG/eNkJBuAjabrb29Hcbzk8gZx/FgMOjxeJxOp8ViMRgMWq2W9N1QA8wLhUKFQjE6OmqxWLxeL2iOJLYCZJVCAukmPgIBrLQUWbgQWb16WkEwf5x6fXjhxsvJGcTcT7SgIPZMDkJ8vFzFF1HsxI2EH4Twm0wvYmbodyeGTP7yl/Dy1+hlI04nMcYwL/GBYfiTJ1hpaaSjxGhE8/NxPj9iGCPS2pjig1joO/NQylQ3U2S2EUDha+oIGAyG7u5uiAlBawtE+G58Pp/T6XS5XLCjCq3YIfNUEUgn8RGeTLByJbJ4MfbgQWwpkCSKE24OQnAQMyemW8MSj/jweLALF8KjIFu3TjcrZdp+lxwymWbZC+mpmbv48PnC4Ulyc5HcXOzy5Vex5/1+ND8/PFqTmxv2sFA29Yi0Nqb4ILhNYzbheyKNJ9otMtsktSZkM38CSqWSx+PhibvS5l805AAEgEBGEkgP8YHrdOg//oEsXIhduEDtBWlpksmZofiLF+H8J3vW2Otj4xAf4bkpixbN5LsJhabtd3W6sN6avgsn+++4xEc0L6WSjAOLFRaGItbmeTxhw3Jzwwa89154qCnmtjiTiKas+CXEx/r1eEPDlBm4LxfpYCUlr3xSk1ZNC2EyAfw/VQTEYrF0+snOqbIKygUCQCB9CbBefPj92KVLyMKF6NGjTEQFDYUm3ByUBbETAyHbt4eiZ/vHIz6qqpD33kPz82cILDZdv4vdvBnu+DdsiA4PH3Y/EZNtX04TSVh8+P3YvXthB1ZOTjikaW1tbGGB4zifH57O8lIAoV9+GSNe6vTig9RGEb+QGNbOoMAiboavjBPo7e0dHh5mvFgoEAgAgYwlwGrxEQ5Gvnw5smULPjTEWAsQ/f2UcB0zrHSNSz9XxwAACsxJREFUQ3yE1756POHpGjIZVlwcQ8FM1+9ODnvEGHQJBNDvvgsvTC0tJcjE6M6jl9qSEMkBj5wc9IsvQloteSX2gceDnT49MQTy1luROwOD+IhNLXPONjY26mcNTpM51YWaAAEgQDsBlooPXKNBtmxBPvlknusyEubndKKffhrpIpl0xGDnzkVmGKf4CIVCJhMxfhDWH1EBMGKMfOA4MVMk5rBHSKNBli1DFizAuVzCpHjFh8kUnuHx2mvhkYzXXgvHZItz/SSOh/1Hy5fHGAIB8RH5WGTa96dPn9oTDbefaQygPkAACCSTAPvEh9cb/iP7gw/wysrYjoBkVj8yL7y/H1mwAFm9OiIIKf7sWbjTjXZ/EOLjzTexsrKImQ3E5nZUv0N4wuzCheH5m/fvT1k/Qg5j3LnzyiBi3CI3F6+qCo2Ph/9RPoQniGrP7OLD5wsHZHsZRXSiLnPYqsNmQw8cIPQHsmgR3toaNmp68TFdRDV0716Y80FpT1YfBgKBiooKD2XGMavNBeOAABBIBwLsEh94TQ2yenXYlRDnn+PJRUxsSxszRDox0pCbG7ndKyE+4pgQGrYUx7Fr18I998KFeFvbK9ujO+/JlSbhBTJ6PbpnD7JmTYj0PZHpKaFXZxcfGBae5JGbi7z1FnblCt7UFKGW4v3K44V371u4MLyLzeBguBakPdQ4H7Da5VUDp/eRzWarqqqCdbbp3YpgPRBgGQHWiI/hYfSLL8ILLmy2lCEiNn6LGY1jcnBiylyQUChEiI8FC9BDhyJCh6F5edF/3Ifc7rCSyMlBli8PqVQTNY3qvPGqqrBKWLgw7FUxGtFNm8K3LFqE9/SENQwxPDM12vrs4iMUCiEI3tAQnrcbhzKYGN6I0lUTYzlDQ682DY6yP1wvoghY7ZKypzlpBWs0mvr6+qRlBxkBASAABEIhFogPlws7cQL95puQWp3aFgnPb43qayPPLFsW3sWN/MQ/54O8ZXLrV3TPnonJpxGd99AQsTcsdvr0RDgTmw3dtStsycKFeH09MdUU3b+fOj4Ul/ggbRgZCQuamPu9/fWv4YJeey28xDdWAvTYscgVuRH2E6W8FB9UrxNZeFg/Re9EM92sW+ptcJwKAiKRqLu7OxUlQ5lAAAhkLIGUig8cxysq0C+/fPU3dAo5T84qjVQbUXJkytqTOYgPHMfu3yfcHxOboUR03iYT8ve/h+dzmM2veLjd6NGjr2xbsABvb391NWZ3Tow9xIq+Sr0x4piQBchHH4WX58T5ibCfuAvER5z0WJ+subl5kPCvsd5UMBAIAIF0IZAy8YEPDKD79uH19VOmXqYQG7GedsGC8CTK6CjmVmvIbEYPH470pMxBfIRCIbcbKyoKkfM9Jztv/NkzAgD2+PHEdAoqEL8fKyoi9Ed01JAYYwkgPqj04HiuBCorK3XJ3rhxrrbAfUAACGQIgVSID7sdO30au3MnFAyyh+IM4bxII/GmpvCIBXWyxdzEB5kjcUBkkpMzy7piBAmvks3JeTXTk5IPO8UHrHahNFFaHgaDwYcPHzocjrS0HowGAkCArQSYFR8Yhj16FF7MEh0qNLWA3O7w7rU5ORhl/UgMiywW5OOPqaG9JiacxnJtTNlYLkZelFPxiA/SWRO9UvdlTuEgHGvWTJmQwYKRj1d+oijvVeQYEsz5oDwR7Dl0uVwPHjyA/WzZ0yJgCRDIDALMiQ9cIgnLDoOBheDCPfeCBeGYXf39M5lHbvNGBvxgZuTj5eQYIhQ6undvOGRqPB82iI/ly7HCwoh1QK++wq628bRjStNYLJYnT56k1AQoHAgAgQwkwIj4sNmw8vKQTMZSftGSYnpDJ5a5kjKFEB/vvhtWLVNnihAhPaZb7jGlhOFhZMkSarjSKVcpygNZty5kNE65OsMXFoiPuKo/WYUYYV4nL8H/U0VAo9E0NjamqnQoFwgAgUwlQLP4QNFw6Kq+PlbjI50pM/tciDoQ8dfJQGSTHpPp/Avx9L4TU0li+W5CCBIOS0pEQ1+3LpTQvL/Uig8ECYdscTrjn1AM4oOFP5OBgQHuZAh/FpoHJgEBIJCmBOgUHyMj4aWkKJqmaOIyOyHx4XaHFxWbza+6ZAwj5mqEJ0B8+mn4PPVD3dF+VuUR0dn7/RPRVKmBSWYI70GG9JgtzgcZ/OPV/JLJ1ToYNcIptSLxHJOZUGPMx3MjpKGTAJfLlcvldJYAeQMBIJCNBOgRH05neKVonFMT0hp7QnM+XC50y5bYYyS5uWHPFPUjkyGffEIkRrdsmRLzg5qMPJ5GBqHbt7+a3kuMhcSa+xnbqhlTvhrUIXVD/OLDYMDOnw9P/jh3Dn/xAq+snIjiGjO8LFlHOGCWAIZh3d3dY2NjzBYLpQEBIJD5BJItPhAkHL2bbYtZ6GvHhMQHiqIFBTG6+bfeCm81R93qFkEmtrDPzcXOnImMKBqzOpMKYEr+y5fjItGr5OPjeGdnvHu4tLXNklIgmBjWmiw6gZEPmw1Zu3aKqS+Fzquor6+MhqOUEQgGg62trbDONmUNAAUDgcwlkGzxkQ2jHdSnwe/He3vDu81N3XU2nMTrDU9BjZj0QJykTk212abIDjJzBMF+/RXv7o5/zkRoZIQqF0IjI6FAgMyPxgOfDz12DFmzJrwBb5yfQAC7f59Y9oIePIju2YOdPh3ebC8lGwrGaXP2JfP5fC0tLbCfbfa1PNQYCNBOINnig3aDoQAgAAQYIuByudra2nw+H0PlQTFAAAhkDQEQH1nT1FBRIJAgAbvd3t7eDhHGEsQGyYEAEJidAIiP2RlBCiCQnQRMJlNnZydCnY2UnSCg1kAACCSbAIiPZBOF/IBAphDQaDT9/f0YhmVKhaAeQAAIsIUAiA+2tATYAQTYRmBwcFBEXS3FNvvAHiAABNKWAIiPtG06MBwI0EyAx+NBhDGaGUP2QCBLCYD4yNKGh2oDgVkJtLe3a7XaWZNBAiAABIBAogRAfCRKDNIDgWwhUFtba7Vas6W2UE8gAAQYJADig0HYUBQQSB8CGIZVVla6XK70MRksBQJAIG0IgPhIm6YCQ4EArQRwHNfr9ZyXHy6X29/ff+/ePR6PJxaLJRKJTCbzZlv8YlpxQ+ZAILsJgPjI7vaH2gMBCoFAINDc3Hzu3Lnr16/fuHGjtLT02rVrFy9eLC0tVSqVOI5T0sIhEAACQGDuBEB8zJ0d3AkEMo8AiqI8Hu/OnTuPHz9+9OjR7du3m5qabDZb5tUUagQEgEAKCYD4SCF8KBoIsJEAiqIymezq1as3btyQyWQQXp2NjQQ2AYE0JwDiI80bEMwHAvQQGB0dhQEPetBCrkAACIRAfMBDAASAABAAAkAACDBKAMQHo7ihMCAABIAAEAACQADEBzwDQAAIAAEgAASAAKMEQHwwihsKAwJAAAgAASAABEB8wDMABIAAEAACQAAIMEoAxAejuKEwIAAEgAAQAAJAAMQHPANAAAgAASAABIAAowRAfDCKGwoDAkAACAABIAAEQHzAMwAEgAAQAAJAAAgwSgDEB6O4oTAgAASAABAAAkAAxAc8A0AACAABIAAEgACjBEB8MIobCgMCQAAIAAEgAARAfMAzAASAABAAAkAACDBKAMQHo7ihMCAABIAAEAACQADEBzwDQAAIAAEgAASAAKMEQHwwihsKAwJAAAgAASAABP4f9ms8mWqNMxYAAAAASUVORK5CYII=)

 最小二乘法应用场景：

![img](data:image/png;base64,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)

假设有m个点（想象成数据），(t1, y1), ..., (tm, ym), 想找到一个直线 

横坐标用t表示（自变量），纵坐标用y表示（因变量），y =c1 + c2 * t （y=kx+b） 能够"最好地贴合“给定的m个数据，量化"最好地贴合”给定数据的方式：**是原数据的y和直线模拟的y的差的平方**，

有了量化标准后，目标就是把m个数据的 原数据的y和直线模拟的y的差的平方 的和 最小化。

 

t1，y1   

y1_预测 = c1 +c2*t1

 

for i = 1 到 m:

   差的总和  += (yi - yi预测)**2

 

![img](data:image/png;base64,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)（SSE，the sum of squared error， 平方差的和). 

```python
import numpy as np
import matplotlib.pyplot as plt
from scipy.special import y1_zeros
# 生成假数据

m = 10  # 有10个数据
t = np.linspace(0, 5, m)  # t1, ..., tm   0到5  总共10个数据， 下一个数据 和 上一个的数据 的差值不变

# 根据t 生成y的思路： y = c2 + c1*t

#   上一步之后， t1,y1  ... tm, ym 都在一条直线上

#  给每个y加一些随机值（噪声），让它偏离这个直线；

true_c1, true_c2 = 2.0, -0.5  # 真实模型参数 y = c1 + c2 * t

noise = np.random.standard_normal(size=m)  / 5
y = true_c1 + true_c2 * t + noise

print(t)
print(y)


# 构造设计矩阵 X（含常数项和变量项）

X = np.vstack([np.ones_like(t), t]).T  # shape: (m, 2)
print(X)

Y = y.reshape(-1, 1)                   # shape: (m, 1)
print(Y)

print("*"*100)

# 直接使用最小二乘法， 直线的参数 c1，c2       也可以用np.linalg.lstsq  

# 预测的c1， c2

c = np.linalg.inv(X.T @ X) @ X.T @ Y
print(c)  # c1 1.92，  c2 -0.47  #  y的预测 = 1.92 + （-0.47）*t

y_pred = X@c

# [[1         0.     1   ]                                        [y1的预测

#  [1.         0.55555556]              [   c1

#  [1.         1.11111111]                                         y2的预测

#  [1.         1.66666667]     @                            =         .

#  [1.         2.22222222]

#  [1.         2.77777778]                                            .

#  [1.         3.33333333]

#  [1.         3.88888889]                  c2]                       .

#  [1.         4.44444444]

#  [1.         5.        ]]                                        ym的预测


# [y1预测         [y1

#  y2预测    -     y2     y预测向量 - y向量 得到的向量，向量里的每个数 都是 预测和实际的差值

#  ...]           ...]

# 横坐标是t， 纵坐标是y，把这些数据点画在图里

plt.figure(figsize=(7, 5))
plt.scatter(t, y, color='red', label='original data')
plt.plot(t, y_pred, color='green', label='fitted data')
plt.xlabel('t')
plt.ylabel('y')
plt.title('least square linear model: y = c1 + c2 * t')
plt.grid(True)
plt.show()

# y = 2 + -0.5t
```

理论：

目标  找到直线相关参数的c1，c2, .... 能把m个数据的 原数据的y和直线模拟的y的差的平方 的和 最小化。

把差的平方的和 用矩阵的符号来表示，可以写成下面这种方式：

![img](data:image/png;base64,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)

![img](data:image/png;base64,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SoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RGASoXHFpZBAARAAASCEoBKBSWI+iAAAiAAAuERgEqFxxaWQQAEQAAEghKASgUliPogAAIgAALhEYBKhccWlkEABEAABIISgEoFJYj6IAACIAAC4RHY4Cp19erVxsbGyINPLBaLF/+0tLQ89NBDVJL+dnR0LC4uhocelkEABEAABFYksMFVqlAo6LpeV1cXiUTa29vn5ua8ieRyuT/+8Y+dnZ0PPfTQ5z//+fPnz3uXx9lKEcjn84ODg3v27Glqaurp6cnlcpWyDDsgAAJVTWCDq5Rt2/fu3evq6qLp0f79+/P5vJ8Bu3LlSltbW1dX1/379/2UR5mABMbGxp599tn5+fmJiYnNmzf//Oc/D2gQ1UEABDYGgY2vUrZt37p16/HHH49EInV1dW+++abPkbt582Z7e/sHH3wgy4+Pj2cymTt37sjMsNO5XO7gwYNvvPFGoVAIu62K2x8ZGdm3b5+cGy0sLOzdu/e9996TbZ06deqLX/zihQsXLMtKJBIvvPDCp59+KgsgDQIgUJsEKqBShUJhZGSkvb29q6tr27ZtL730Uk9PzxtvvMFA79y5873vfe+ZZ57ZvXt3W1vba6+99vWvf50W32ZnZ3fu3Pnwww9HIhF+b8SviN566y02EjAxNjZWX18fiUQ2b9588eJFn9auXr06NTXFhWdmZp544glFt/hsSIlCodDX13fo0CGfs8CQ3PA2WygUiokK+X/gwIGlpSU2MjMz09ra6joQFy9ebGho+PWvf82FkQABEKhlAkFVil78bN269cqVK7Zt5/N5TdMaGhpM0ySst27damtrO378+L1792zbvnTpUkNDw8GDBzlmLS0t7du3b9OmTe+//z6PxKVLl5qamiYnJzknYEK+oHrmmWfm5+dLNZjP5/fv33/06FH2vFQL5ZWfmJhobW398MMPy6vurGVZ1unTpyvbi6GhoXg8/s9//tPZnG3bN27ciMfjY2Nj8uzQ0NDzzz8v51i2bS8sLLz44ouHDx9ez5Ise4E0CIBA2ASCqhQFoN/85jfs6OjoqJSBoaGh7du33759mwosLi5+7Wtfk8tuc3NzTz75ZDwev3HjBhuZn5/ftWvXzMwM5wRPLCwsvPDCC/SCStO0UlfPLl682NLScunSpeCe+LewtLR04MABTdMqGLVN09y1a9fdu3f9u+FdMpfLPf/go0gO1yoUCocPH1Ze8s3MzDQ3N//5z3/mYvl8/vDhw6+++uqnn35azBQXRgIEQKBGCARVKcMwIpHIT3/6Uw76586dGxoaokd1il9btmzhp+zFxUVN0/7+978z38nJyU2bNnV2dt67d69QKPzwhz8cGxuzLKujo0PqFpcPkrh582Zra2upL6ioxWPHjvnZJRjEPWfdGzduNDc3y+VTZ5lScyquUteuXfvKV77S39/P14DTpdHR0cbGRvnYsbi42NHR8YMf/IAK5/P573//+wMDA7dv33711VeHh4edRpADAiBQgwSCqtTMzAx9IWnLli39/f3T09MyVNFDdCQSqa+vf/HFF998803nN5Cy2WwkEhkaGrJte2pqqq2tjVcLwxiPkZERekGlBE3vtu7fv79nz559+/bxQlkul3vppZeeeuqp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)

其中，y， A和c分别代表 原始数据的y向量，数据矩阵（对应代码里的X）和 参数向量，

Ac得到的是 预测的y的向量

![img](data:image/png;base64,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)

现在通过找到向量c，来最小化 y-Ac 的长度的平方 （SSE：Sum of Squred Error）。

可以联想投影矩阵：

要想让 y-Ac 的长度的平方最少，

y在A的列空间的投影点，是A列空间里所有的点里，**距离y最短的点**。

 **Ac就是y在A的列空间的投影的向量**！

根据投影矩阵的公式：

```python
\1. P = A @ np.linalg.inv(A.T @ A) @ A.T

\2. P@y = A @ c = A @ np.linalg.inv(A.T @ A) @ A.T @ y

 

A @ c = A @ np.linalg.inv(A.T @ A) @ A.T @ y

\3. c = np.linalg.inv(A.T @ A) @ A.T @ y

 

步骤3 对应 这行代码：

\# 最小二乘法解: c = (X.T X)^(-1) X.T y  (投影解）

c = np.linalg.inv(X.T @ X) @ X.T @ Y

 

X@c = X @ np.linalg.inv(X.T @ X) @ X.T @ Y
```

==可以不用专门写np.linalg.inv(X.T @ X) @ X.T @ Y 去得到参数，通过np.linalg.lstsq直接计算==

==np.linalg.lstsq==

参数和返回值解释：

a：二维数组（矩阵），形状是m*n，表示自变量  代表我们的数据的自变量X

b：一维数组/二维数组，形状是(m,)或者(m,k), 表示因变量，观测值/标签  Y

rcond: 默认是None

![](C:\Users\kangw\Desktop\学习资料\Pictures\np.linalg.lstsq返回参数.png)

np.linalg.lstsq的返回值有4个，第一个是最关心的模型的系数/权重  c

X@c 生成预测的y向量



Xc = Y  # Y向量，并没有在X的列空间内，m*n (m >= n)

X的行数m更多，所以X的列向量是在m维的空间里，X里只有n列，所以X列向量能生成的空间的维数 最多是n ，n<=m, Y它是在m维空间内的向量，很难落在X的列空间内

Xc = Y 这个方程很可能是无解的

​            X.     T@X@c = X.T@y (正规方程）

c = (X.T@X)的逆 @ X.T@y   # 最小二乘法解: c = (X.T X)^(-1) X.T y  (投影解）



### 奇异值分解

方形矩阵可以计算特征值和特征向量后，做对角化 V@D@inv(V)；对称矩阵可以对角化成V@D@V.T, 奇异值分解是这种计算的延申，它针对任意形状m*n的矩阵做分解，分解成三个矩阵的乘法：把一个矩阵 A 用三个矩阵的乘法表示，三个矩阵乘法的结果和A是一样的

![img](data:image/png;base64,iVBORw0KGgoAAAANSUhEUgAAAHUAAAAmCAYAAAD6HtTlAAAIbUlEQVR4AeyZZahUWxTH13l2XxMTxbh2BzYo9gcLEURRVAwwsLGxMTFAVAwUUTE+iIFid7cYIGJ3t2K8N7+Fezgzc+bMneub8TnvXO46O9Y+e6+z/3vVnr/+9v4Sbgf+Eu8v4XbAAzXhIBXxQPVATcAdSMBP8jTVAzUBdyABP8nT1P8YqB8+fJDHjx+70ufPn12l9kB13Z5UM1P1ImB1795dOnToINOmTZMxY8ZIhQoVpGPHjtqePHmyNGjQQBYtWuQ6vweq6/bEl3nnzh0pVaqU7N+/XxYsWCAjRoyQLFmyyLBhw7S9cOFCmTp1qpQpU8ZVMA9U1+2JL/PChQvSpk0bSZcunS588eJFLUuXLq0lD7S5QIECVMOSB2rYrYk/o1q1alK1alX/wqdPn1atLFSokL+vUaNGYgfZz7BVfgnUt2/fSosWLWTu3Lm2KX9P9evXr3LgwAHZvHmznD17Vu7duyc7duzQNnUj1ZUrV7SfvgcPHsi+ffuEPvgvXryQbdu26TvME4kOHz4s375941Ux61+9etUf5FC3j2Gg76JZTp48qWsgJ4TcvI/pNVr6+vVrOXXqlFSqVEmyZs3Kq0pFihSRTJkyaT3c45dA3bhxoxw7dkwePnwYbv649X/8+FF90Zo1a4TTXL58eZk3b56C9urVK5Xj+/fvKi9+CT4btnTpUsGXMQAQunTpIl27dpWZM2fqu4BuaPfu3TJr1izp2bOnjunTp488f/6cV8WsP2DAAElOTlbCF5oDo4N8j0+fPsnWrVuFd5Gzd+/egkaaw+Ebov9PnjyR27dva2CkHVE8Ug3q3bt3Zf78+boUGquV3/jIkSOHTJw4UUaNGqUnmWBi7dq1GmAAHqKlSZNGevXqJZs2bZIqVaoIWrRu3Tpp1aoVbKlfv75uNg00GfAIWAwRqBw9elTu378vI0eOFAB68+YNw8WsP2fOHF2/cOHCsmLFCunbt6+kTZtWx/DInDmzTJgwQS3cpEmT5MyZMzJ8+HB9B74hJ39qeJHKVIGKCSGsRnAWwGzhwKn/brrgCzbY7OrVq0uuXLkcxcGy5M+fX4oWLRrAtyxL04i6desKYI0bN06cDizmr3///oK2v3z5MmCOvHnzSs6cOYV8kzkCmD8bhw4dEvYQbbUs62dvYMGYMr4o1+5PA0eEb6UK1OPHj8uNGzc05OYDMT2YtvDLxIfDRmHKWA3TZlnOGwbw5H+kC4y1U/bs2TVtQPPwdWgp89rHUGdcrVq1BN9H21DGjBkFHoecw2X6TckhWbx4sQwZMiREO80Y5rx8+XKIPzX8SGXUoCIofgihkpKSdH78Ch+hjd/4QGsIPDhoycnJjpIA0IkTJ6ROnTqOfDrRcnJE6rNnz9bAinowodFovb0fUPPkyaOm+dGjR3aW1letWiWY/sqVK2vb/rh06ZKa/3r16sn58+dl9erV0qlTJ8GX28dFqkcN6pYtW9SscUoxYblz55b3799r9BdpsVjz8YN3fAk8ZqtYsWKOywE8QQiRpuOAn534ws6dO8uPHz/UJDP3T5a/aNKkiQZN/g5fBZ9p8shgUK9duyZ79uxRv25ZoVYE379kyRKNxtForgvx+U2bNvXNnPL/qEB99uyZrF+/Xvr16xfg/N38h10UtHno0KFSrly5qIjNu3Xrln0qx/q5c+dUQypWrChJSUmOYwCdFCFfvnyOfNNJajF69GgpUaKE3Lx5U2bMmOFPX8wYp9KyLD308DhAlBApC6kffhS/S1+sKMWgYrYwu/iq4sWLqzxsDnkTYGGWtdPlgWkaP358SKpgUoZw5YYNGySc5pnlkM/404YNG5rukBJ/SvKORoUwgzr4NsBMnz69oC32KDZoaECzYMGC2ibu0IrvQc7M9zOPrxnT/xSDir0nMScIMEn59u3bNU8DULQ4JZISgGC2oyGiWMsKNVf29dCKlPhTUgg3f2qfExNIGjN27Fhp3bq1naV1DjNWShu2B+afJuaXIJK9WblypQwaNMh/BQg/VpQiUDEdfBymiI0zGkXO9uXLF5UtOHnWzjg+CFjIH0lT0DCnpQGeW6RI/pR3+WbAZD7cjWWFHqply5bJ3r17GR5AmH60mpQG4IMtXMDgGDRSBCqmg5SFZJoQ305Eash1/fp1ClcCeML5gQMHSjSEbyNocJsc+SBMK9bAaSwRJQfT5NdOY+jDlHOIObDTp0931C6+BR9OpM07dsItYWrRUA4+Jr9bt272ITGtRwQVwZYvX64//xA8BEtjkmM2NJgX3Ob0EqIDUjQ0ePBgiRRcsLlsJP6Pm6PgtYleue3hRgk5gvmmDaDcRB05ckSvBMP5XoAiNXKSiz60FavAVSFmF7dl1oh16Qoq5orrsAwZMogJjuwCsQHw6CNcp03djdCiaPwpY9kkJ6Ds66CB7du316u/4EiZK01MKJtbtmxZ+2shdVI27n3JU/GHWAg74X7g8xMZJhrwgidBU3EB7Efbtm1dc+Lgd/+NtiOo7969k2bNmmnEyaX9zp07pWbNmvL06VP/mphiAOJynE7G0SZsp60Uxwfax91v7dq19RKc1AETz71uu3bthPvW5s2bu0rEfSvXfxwK0ihzMW8vif6nTJki7BHWwUmTkSVbtmx6qY8MlhXqj10F+UWmI6gItGvXLr33JAKEiH7tuV2PHj0C+IyBMJW/KFOqX8fEcWNz8OBBadmypTRu3Fh/FuQnLH6rjDQxtzyYab4jJRS8J2Z+3AAWjl+MjHsyvHiUjqDGY+FYrWFZlpQsWVIwexCBUyTTHQtZatSoEfHH7Fisy5wJByof9X8nD9QEPAEeqB6oCbgDCfhJnqZ6oCbgDvyJnxRBZk9TI2zQn8j2QP0TUYsgswdqhA36E9n/AAAA//+6c/u4AAAABklEQVQDAEQTHNNF2WceAAAAAElFTkSuQmCC)， U和V都是正交矩阵，中间的Σ是对角矩阵

分解成上述矩阵乘法的过程：奇异值分解

奇异值：中间对角线矩阵 对角线的数值

U：左奇异向量矩阵

V/V.T：右奇异向量 



#### 1.使用Numpy执行奇异值分解（SVD）

```python
import numpy as np

 

A = np.array([[1, 2], [3, 4], [5, 6]])

U, Sigma, VT = np.linalg.svd(A)#参数：直接矩阵A
#关注形状
#  A:3*2   M*N
#  U:3*3   M*M
#  S:np.linalg.svd直接返回所有奇异值，以numpy数组的形式存储，不像公式那样，中间是对角线矩阵
#      假如S是对角线矩阵的话，要让他们三个能够做矩阵乘法  S的形状得是  M*N的对角线矩阵
#  V:2*2   N*N

print("U:\n", U)

print("奇异值Sigma:\n", Sigma)

print("V^T:\n", VT)
```

 接收参数：任意形状的矩阵

 full_matrices: 

默认是True；U是m * m的正交矩阵，VT是n*n的正交矩阵

为False时，r=min(m,n), U会是m * r的矩阵，VT是r * n的矩阵，只保留必要的部分来计算和存储

  其余参数默认，full_matrices大部分时候也默认



==返回的内容可以看成元组，贴合U，Σ，V.T的分解形式。==

 U：左奇异向量构成的正交矩阵，满足U.T@U是单位矩阵，形状是m*m

 Σ：非负的奇异值，从大到小排列，形状是m*n, 在np.linalg.svd的返回结果里是一个一维数组，而非矩阵。  奇异值返回数组，一定从大到下排列的

  V.     .T：右奇异向量构成的正交矩阵，满足V.T@V是单位矩阵,形状是n*n

  

```python
 \# 从分解结果里，得到A

A = np.array([[1, 3], [1, 9], [5, 6]])

U, Sigma, VT = np.linalg.svd(A)

 

print("U:\n", U)

print("奇异值Sigma:\n", Sigma)

print("V^T:\n", VT)

 

\# 将Sigma恢复为3x2对角矩阵 np.fill_diagonal

Sigma_matrix = np.zeros_like(A, dtype=float)#按A的形状，生成一个全是0的3*2数组


#np.fill_diagonal（填充的矩阵A，填充值Z）在A的对角线上填充Z 
np.fill_diagonal(Sigma_matrix, Sigma)

#奇异值已经填到了对角线矩阵上
U@Sigma_matrix@VT  #结果是A
```

#### 2.SVD（奇异值分解）和特征值，特征向量的关系

假设A可以进行奇异值分解， 表示为：![img](data:image/png;base64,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)

计算A@A.T: 

![img](data:image/png;base64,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)

可见，A@A.T的特征值   为A的奇异值的平方Σ^2, 它的特征向量矩阵 则为A的左奇异向量矩阵 U

 

A的左奇异矩阵U，就是[A@A.T](https://docs.qq.com/doc/A@A.Tde)的特征向量矩阵； A的奇异值的平方就是[A@A.T](https://docs.qq.com/doc/A@A.Tde)的特征值 

 

   计算：A.T@A:

  ![img](data:image/png;base64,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)

 

 可见，A.T@A的特征值为A的奇异值的平方Σ^2, 而它的特征向量矩阵V 则为A的右奇异向量矩阵VT的转置



所以V是A.T@A的特征向量构成的矩阵，np.linalg.svd生成的元组的第三个数据  就是V.T	 U, Sigma, VT = np.linalg.svd(A)

 

   A的奇异值的平方是 A@A.T 和A.T@A的特征值，而它们的特征值一定是非负的，所以它们特征值的平方根(开根号）就是矩阵A的奇异值。



==A是对称矩阵的情况下==

对于A.T@A来说 ，奇异值和特征值是一样的，奇异值分解出来的U 和 特征向量矩阵V是一样的

对于对称矩阵来说，奇异值分解  和 特征向量 特征值 是一个东西

==对于大部分矩阵来说==

A的奇异值和A的特征值没什么关系

A.T@A， A  ， A.T@A ,A@A.T 的特征值 和 奇异值有关系

#### 3.奇异值在低秩矩阵估计中的应用

![img](data:image/png;base64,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)

  直观解释：

​      矩阵按奇异值分解后，可以看作是由不同方向上的特征模式组合而成，每个特征模式由 U和 VT 中的向量构成的外积表示，奇异值的大小表示这些模式的重要程度。选择较大的奇异值进行重建，意味着我们只保留了最重要的模式，可以较准确地近似原矩阵，忽略掉相对不重要的信息。	

r = min(m,n)

U@Sigma -> [ 奇异值1 x *U的第一列， 奇异值2 x* U的第二列, ... 奇异值r x U的第r列]

U@Sigma@VT

​    ![img](data:image/png;base64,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S6SpXUgqHyEgBISAEBACQqCnERBp6unmVeWEgBAQAlVGQLoJge5CQKSpu9pL2goBISAEhIAQEAJDhIBI0xABr2KFQJURkG5CQAgIASEwKwIiTbNiIh8hIASEgBAQAkJACMyCgEjTLJBU2UO6CQEhkIXA73//e5tnnnk6KqNHj7bp06dnFd8zfq+//ro99thj9sgjj+TKs88+2zP1VUWEQFkERJrKIqb4QkAIVA6Bz33uczZmzJiaXh/5yEfszjvvtOeee66QQBRuu+02Q6644gr785//bNtss40tsMACtTwhC1OmTKnd9+LFsccea6uvvrrts88+tv/++9t6661na6yxhk2cODHcf/nLX7att97aXnzxxV6svuo0WAh0cTkiTV3ceFJdCAiBmQh88IMftJ/97Gc2bNjMKe2WW24J91hOZsao/3f48OE2atSoIMsuu6xtueWWdvjhh9sdd9xhV155pW200UYhg3/961/BEhNueuzPK6+8EixpU6dOtSOOOMJ+9atf2TLLLGPrrruu/fGPf7Tf/e53dtRRR9lHP/pRm3POOXus9qqOECiGwMwZplhcxRICQkAIVBYBrE077rhjTb+jjz7aTj311Np9MxdJkgTicPzxx9sJJ5xgDzzwgF100UXNZFX5NPfee68tueSSBgFFWbborr/+ehs3bpwlSYKXPf/88wMsesFTf4RAHyEg0tRHja2qcxfh4AAAEABJREFUCoFeRiBJEttzzz1t7bXXDtV8++23beeddzYW/uDRwp8kSYK1CQvMpEmTwpZfC9lVMumIESNs8803r+l29913G9ansWPH1vwWXXRR22STTWr3uhAC/YaASFO/tbjq230IVFTjk046yVhQsUhURUUOg3MeZ9555w0qcQ5p7733bhvJwZq1yiqrhC27UEAP/VlwwQVtvvnmq9Xo4osvtoUWWsg+9KEP1fxGjhw54JxXLUAXQqBPEBBp6pOGVjWFQDsRePzxx8OZl6efftogJu3Mu9W8Vl11VTvwwANr2XBGh/M4WJ5qnk1eJEli++23Xzgg3WQWXZEMC9MNN9xgK6ywgr3//e/vCp2lpBAYDAREmppHWSmFQF8iAPk45phjjMPWLK4vv/xy5XD44he/aOPHj6/pBYlq9XxTLbM+uMB6yLZmfJ6pD6qtKgqBhgiINDWESBGEgBCIEbj11lvDAesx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)

上面的求和公式，完全契合 U@Sigma@VT

选了所有的奇异值，及其对应U列向量和VT行向量的外积，它们求和自然把A给重现出来，但实际上可以只选最大的那几个奇异值去近似A



低秩近似：只取前几个较大的奇异值重建矩阵，用于压缩数据、降维等

```python
# 使用前k个奇异值重建矩阵
k = 1
A_approx = U[:, :k] @ np.diag(Sigma[:k]) @ VT[:k, :]
#                 m*k        k*k                     k*n
print("近似矩阵:\n", A_approx)





k=np.arange(0,100)

A_approx =U[:,k]@np.diag(S[k])@V[k,:]


```

回看对图片用SVD重建的代码：



```python
import matplotlib.pyplot as plt

from PIL import Image

 

\# 导入图片

pic = Image.open('Einstein_tongue.jpg')

print(pic)

 

\# 看图

plt.imshow(pic)

plt.show()

 

 

\# 图片转化为浮点数数组

pic = np.array(pic)

 

plt.imshow(pic, cmap='gray')

plt.show()

 

 

 

\# 对图片矩阵做奇异值分解：pic = U@Σ@VT

U,S,VT = np.linalg.svd(pic)

 

 

\# 选择最大的50个奇异值，及其对应的U的列向量和VT的行向量

comps = np.arange(0, 50) # [0,1,2,3,...49]

 

\# 低秩矩阵估计 用于重建图片

reconPic = U[:,comps]@np.diag(S[comps])@V[comps,:]

​                 \#m*k         k*k                 k*n

\# 展示原始图片 和  重建的图片

plt.figure(figsize=(5,10))

plt.subplot(1,2,1)

plt.imshow(pic,cmap='gray')

plt.title('Original')

plt.axis('off')

 

plt.subplot(1,2,2)

plt.imshow(reconPic,cmap='gray')

plt.title(f'Components {comps[0]}-{comps[-1]}')

plt.axis('off')

plt.show()

```

#### 4.奇异值为0的含义

奇异值为0 等同于 矩阵存在线性相关的行或列  (矩阵的秩 < min(m,n))。

   矩阵的秩（rank）等于   非零奇异值的数量。

  np.linalg.matrix_rank 内部实现通过SVD来算的， 利用 矩阵的秩（rank）等于   非零奇异值的数量 这一点。

```python
rank_A = np.linalg.matrix_rank(A)

print("矩阵的秩:", rank_A)

print("非零奇异值的数量:", np.sum(Sigma > 10**(-10)))
```

