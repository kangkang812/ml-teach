# GIT

Git 是一个**分布式版本控制系统**，用于**跟踪文件的修改历史、管理代码版本、支持多团队协作开发**。它的核心优势是分布式架构（每个开发者都有完整的版本库）、分支管理灵活（支持并行开发）、数据安全性高（底层采用哈希算法验证）。

### 核心概念

- **仓库（Repository）**：存储代码版本的地方，分为本地仓库（`.git` 目录）和远程仓库（如 GitHub、GitLab 上的仓库）。
- **提交（Commit）**：将暂存区的修改保存为一个 “版本快照”，每个提交有唯一的哈希 ID，用于追溯历史。
- **分支（Branch）**：从主分支（如 `main`）分离出的 “并行开发线”，可独立开发功能，最后合并回主分支。
- **暂存区（Staging Area）**：介于工作区和版本库之间的区域，用于临时存放待提交的修改。
- **工作区（Working Directory）**：本地磁盘上实际编辑文件的目录。

### 常用工作流程

1. **初始化 / 克隆仓库**
   - 本地初始化：`git init`（创建本地仓库）。
   - 克隆远程仓库：`git clone <远程仓库地址>`（下载完整仓库到本地）。
2. **修改与提交**
   - 编辑文件后，将修改加入暂存区：`git add <文件名>` 或 `git add .`（添加所有修改）。
   - 提交到本地版本库：`git commit -m "提交说明"`。
3. **分支管理**
   - 创建并切换分支：`git switch -c <分支名>`。
   - 切换分支：`git switch <分支名>`。
   - 合并分支：`git merge <待合并分支名>`（若有冲突需手动解决）。
4. **远程协作**
   - 推送本地提交到远程：`git push <远程仓库名> <分支名>`。
   - 拉取远程修改到本地：`git pull <远程仓库名> <分支名>`（等同于 `git fetch + git merge`）。

### 解决冲突的关键

当两个分支修改了**同一文件的同一部分**，合并时会触发冲突。需手动编辑冲突文件（删除 `<<<<<<<` `=======` `>>>>>>>` 标记，整合内容），再执行 `git add <文件>` 和 `git commit` 完成合并。

### 优势总结

- **分布式开发**：无需依赖中央服务器，开发者可离线工作，提交历史完整。
- **分支灵活**：支持多分支并行开发（如功能分支、修复分支），合并操作简单。
- **版本追溯**：可通过提交 ID 快速回退到任意历史版本，保障代码安全性。

## GIT日常8连

初始化仓库 → 新建分支开发 → 提交 → 合并 → rebase → 回滚 → 暂存 → 查看历史

1.==.初始化仓库==

mkdir git-demo && cd git-demo：
先创建名为 git-demo 的文件夹，再进入该文件夹（&& 表示前一条命令成功后执行下一条）。

git init：
初始化一个本地 Git 仓库，此时 Git 会在文件夹中创建隐藏的 .git 目录，用于跟踪版本变化。

echo "Hello" > app.txt：
在当前目录创建 app.txt 文件，并向其中写入内容 Hello。

git add app.txt：
将 app.txt 文件加入 Git 的暂存区（暂存区是 Git 用于临时保存待提交文件的区域）。

git commit -m "init: first commit"：
把暂存区的文件提交到本地版本库，-m 后的字符串是提交说明，用于记录这次提交的目的。

git status：
查看当前 Git 仓库的状态（比如是否有未暂存、未提交的文件等1）

2.==新建立分支开发==

git switch -c feature/login：
创建并切换到名为 feature/login 的新分支（-c 表示 “create 分支并 switch 过去”）。分支是 Git 用于并行开发的重要机制，不同分支的修改不会互相干扰。

echo "add login page" >> app.txt：
向 app.txt 文件追加内容 add login page（>> 表示 “追加”，不会覆盖原有内容）。

git add .：
将当前目录下所有修改过的文件加入暂存区（. 表示 “当前目录”）。

git commit -m "feat(login): add login page"：
把暂存区的修改提交到 feature/login 分支的版本库，提交说明表明这是一个登录功能的新增

 3.==同时 main 也有新提交==

git switch main：
切换回主分支（main 分支），主分支通常用于保存稳定的代码版本。

echo "update readme" > README.md：
创建 README.md 文件，并向其中写入内容 update readme（> 表示 “覆盖写入”，若文件已存在则替换内容）。

git add README.md：
将 README.md 文件加入暂存区。

git commit -m "docs: add readme"：
把 README.md 的修改提交到 main 分支的版本库，提交说明表明这是一个文档类（docs）的修改。

4.==合并（merge）方式==
git merge feature/login  # 会产生一个合并提交。

我们在main添加了新内容，然后感觉分支feature/login对老内容的修改是我们需要的，所以将其合并到main中来。
所以此时的main既有新添加的内容，也有新分支中修改后的内容。

合并的时候出现一个窗口

```linux
Merge branch 'feature/login'
# Please enter a commit message to explain why this merge is necessary,
# especially if it merges an updated upstream into a topic branch.
#
# Lines starting with '#' will be ignored, and an empty message aborts
# the commit.
～
～
```

～这个窗口是一个提示窗口，我们只需要将其关闭。
多按几次Esc，再按:wq 回车

5.==回滚错误提交==
假设刚才改错了一次：
echo "wrong code" >> app.txt
git add app.txt
git commit -m "feat(login): wrong code"

发现有问题：
git reset --hard HEAD~1       # 撤掉提交，保留改动

HEAD是什么？
在Git里，HEAD表示：
当前所在分支的最新提交，也就是当前代码快照。可以理解为：
	它是一个“指针”，指向当前分支的最新提交；
	每次 commit，HEAD都会随之往前移动一格。

6.==临时保存（stash）==—— 在一个分支中做的没提交的操作先保存起来，在另一个分支中恢复这些操作再提交
echo "git stash" >> app.txt  # 重点是我不提交就要切换分支
git stash  					 # 将刚刚做的操作记录下来
git switch feature/login     # 切到另一个分支
git stash pop  				 # 弹出来	，早期分支中没提交的那个内容就被弹出到这个新分支了。
git commit -am "git stash pop"

7.==出现冲突时==
文件内容不一致，git无法决定保留谁。


echo "main\nhello3\n" > hello3.txt  # 确保在main分支中，建立新文件hello.txt
git add hello3.txt
git commit -m "hello3.txt"
git switch -c v3

在新分支中将文件hello3.txt改的面目全非
vim hello3.txt  文件内容如下
v3
hello3
new v3

git add hello3.txt
git commit -m "v3: hello.txt"
git switch main
git merge v3
此时会产生冲突，出现一个新的界面如下：

<<<<<<< HEAD       # 当前分支中文件的内容
main
hello3
=======            # 分隔符
v3
hello3
new v3
>>>>>>> v3         # 另一个分支中文件的呢绒

这个新界面可能用vi或者nano打开的。
此时机器的意思就是它没办法帮你决定合并分支后保留哪些内容。
此时，我们直接修改这个文件变成你想要的样子再保存即可。

git add hello3.txt    # ‼️
git merge --continue  # 刚才合并的时候因为不知道如何处理文件，现在改好了继续合并即可。

## 一、初始化场景——在桌面新建练习仓，准备好分支、冲突与“隐藏 bug”：

mkdir -p ~/Desktop/git-lab && cd ~/Desktop/git-lab
git init
git config user.name "Tom"
git config user.email "tom@google.com"

==初始提交==

printf "1\n2\n3\n" > numbers.txt
echo "Hello" > app.txt
git add .
git commit -m "init: numbers + app"

==再来两次提交==

echo "4" >> numbers.txt
git commit -am "feat(numbers): append 4"

==-a 代表自动将所有已被追踪（tracked）的修改文件添加到暂存区。它不会添加新的未追踪文件（即你刚创建但还没用git add过的文件==）。

==-m 后面跟引号包裹的字符串，表示提交说明。否则git会打开默认编辑器（如vim）让你输入说明。==

echo world >> app.txt
git commit -am "feat(app): say world"
git tag v1          # 记录“已知良好”版本

==制造一个“bug”提交（假设这里将world改坏）==

sed -i '' 's/world/wrold/' app.txt
git commit -am "bug(app): typo 'world' -> 'wrold'"

==再加两个普通提交，掩盖 bug==

date +%s >> build.txt
git add build.txt
git commit -m "chore(build): add build stamp"

echo "readme line A" > README.md
git add README.md
git commit -m "docs: add README line A"

==准备一个会冲突的分支==

git switch -c feature/refactor

==创建并切换到一个新的分支feature/refactor。-c参数是create，早期写成git checkout -b feature/refactor==

==此时可以使用git status看看状态==

sed -i '' 's/Hello/Hi/' app.txt
sed -i '' 's/readme line A/readme line FEATURE/' README.md
git commit -am "refactor(app): greet Hi; docs tweak"

==回到 main，改同一行以制造冲突==

git switch -  # 切换回上一个分支，可以通过git branch查看所有分支
git switch main
sed -i '' 's/readme line A/readme line MAIN/' README.md
git commit -am "docs: tweak README line on main"

==展示历史==

git log --oneline --graph --decorate --all --max-count=12

==git log 查看提交历史==

--oneline 		每个提交显示一行（简短哈希 + 提交信息），更紧凑
--graph 		以ASCII图形显示分支和合并的关系（左侧的分支线）
--decorate 		在提交旁边显示分支名、标签等（如 HEAD -> main, origin/main）
--all 			显示所有分支的历史（不只当前分支）
--max-count=12 	只显示最近 12 条提交记录（防止太长）

==这里我们会得到如下输出==

* 6474694 (HEAD -> main) docs: tweak README line on main
| * a108a03 (feature/refactor) refactor(app): greet Hi; docs tweak
|/  
* ada4a10 docs: add README line A
* b77ded6 chore(build): add build stamp
* b4cbcb2 bug(app): typo 'world' -> 'wrold'
* 21ec949 (tag: v1) feat(app): say world
* 6a2abe9 feat(numbers): append 4
* 5f4bbb5 init: numbers + app

==下面我们要重点说一下这个输出格式==

每一行代表一次提交（commit）。前面的十六进制是提交哈希，可以用git show 数字来显示详细信息。
可以从最后一行向上看，最后一行是第一次操作。
左边的竖线（|、/）和星号（*）表示分支的拓扑结构（谁从谁分出来、哪里合并）。

* 					一个提交（commit）git
/ 					分支分叉或合并的节点 
HEAD 				当前检出的提交（你现在“停留”的地方）
(HEAD -> main) 		表示你当前在 main 分支，HEAD 指向它
(feature/refactor) 	表示这是另一个分支的最新提交
(tag: v1) 			表示该提交打了一个标签 v1

==feat 	 新功能
fix		 修复，比如修正逻辑或报错
docs	 文档变更修改，比如README、注释等
style	 代码格式调整，比如改空格、缩进、风格但不改逻辑
refactor 重构，比如优化代码结构，不改变行为
perf	 性能优化，比如改进执行效率
test	 测试相关，比如添加或修改测试代码
chore	 构建、依赖或配置，比如改 build 脚本、依赖、CI/CD 配置
build	 构建系统相关，比如webpack、makefile、CMake 修改
ci 		 持续集成相关，比如修改 CI 配置文件
revert 	 回滚之前的提交，比如撤销错误提交==

括号里的部分叫scope（作用范围），表示改动影响的模块或文件夹。
比如：
feat(numbers): append 4  表示在numbers模块里添加新功能
bug(app): typo 'world' -> 'wrold'  表示app模块里引入了拼写错误
chore(build): add build stamp
scope是可选的但推荐使用，它让你一眼就知道改动发生在哪个部分。
git commit -am "bug(app): typo 'world' -> 'wrold'"
比如这种就是一个例子

到底为止，两个分支中的文件内容已经不一致了（README.md）
==昨天我们合并分支的时候冲突出现，今天我们打算rebase的时候产生这个冲突并解决==。

## 二、Rebase清理和解决冲突——把feature/refactor线性地挪到main最新之上，并解决冲突。

git switch feature/refactor
git rebase main

==把你当前分支的提交重新放到main分支的最新提交之后，让历史变得线性、干净。==

==所谓的rebase就是==

main:    A──B──C
              \
feature:       D──E
将其变为
main:    A──B──C──D'──E'

此时git会把你当前分支（比如 feature/refactor）的提交，一个个“重放”到main最新版本之后。

但如果你和main修改了同一个文件的同一部分内容，Git就不知道该保留谁的版本，这时就会产生冲突（conflict）。

==这里会报冲突（README.md），按提示处理：==

git status

打开 README.md，我们会看到
<<<<<<< HEAD

readme line MAIN

readme line FEATURE
>>>>>>> a108a03 (refactor(app): greet Hi; docs tweak)
>>>>>>> 这个是git生成的内容，此时我们只需要将冲突标记 <<<<<<< … >>>>>>> 合并为你想要的最终内容。
>>>>>>> 至于想编程什么随便我们自己，比如整个文件就变成下面一行
>>>>>>> readme line MAIN+FEATURE
>>>>>>> 然后：

git add README.md
git rebase --continue

验证线性历史 & 工作区状态：

git log --oneline --graph --decorate --all --max-count=12
git status

# DOCKER

***Docker 是什么 ？ :* **

**A platform for building running and shipping applications**

**Docker是一个软件，和Linux是无关的，不是Linux的一部分**

**Docker是一个软件，主要负责容器化。**

**容器化：一个非常迷你的linux作为基础系统，在其上安装我们所需要的软件。**



**解决了什么问题：	这个应用在我的电脑能运行，那么在别人的电脑也能运行 **

**为什么这个应用（APP）在只在我的电脑能运行? **

	**1、可能存在应用所需文件丢失**
	
	**2、软件版本不匹配（比如一个应用是MySQL的版本是8.4 ，一个应用MySQL的版本是5.6）**
	
	**3、不同电脑的环境变量配置不一样**

如果应用需要特定版本的python和mysql，docker可以把应用需要的特定版本的python和mysql打包，然后就能在其他有docker电脑上跑这个应用了

More: 如果你想跑/改写一个正在开发的应用，你可能一开始要花大量时间下载应用的编程语言，依赖的各种包，调机器的环境变量等等

## 一、镜像

### 获取镜像

```bash
#从dockerhub获取镜像
sudo docker pull 镜像名:版本号
sudo docker pull ubuntu							#默认下载latest版本的Ubuntu		
sudo docker pull ubuntu:24.04					#下载24.04版本的Ubuntu


#使用镜像生成容器
sudo docker run -it --rm 镜像名:版本号 bash
#-it 开启一个交互式的终端
#--rm 容器退出时删除该容器
#bash  可以不写，默认bash；如果写了则确定运行bash
```

### 查看镜像

```bash
#查看电脑上下载了那些镜像
sudo docker image ls
sudo docker images -a -q
#-a: 查看所有镜像（默认参数 -a）
#-q: 显示镜像的ID

sudo docker search 镜像名 						#用于在 Docker Hub上搜索相关镜像
sudo docker info							  #查看docker的详细信息（版本号，镜像数，容器数等信息）
sudo docker image inspect 镜像ID/镜像名		   #查看某个镜像的详细信息（版本号，创建时间等）
sudo docker inspect 镜像ID/镜像名			   #查看某个镜像的详细信息（版本号，创建时间等）
```

### 删除镜像

```bash
sudo docker rmi -f 镜像ID					#删除镜像，如果镜像里有正在运行的容器，则需删除容器再删除镜像
#-f 强制删除

docker images -aq						#查看所有镜像ID

#反引号是 命令替换（Command Substitution） 的语法，
#它的作用是：先执行反引号中的命令，然后把它的输出结果当作参数传给外层命令。
#$()与反引号作用等价
echo `docker images -aq`				#反引号可以将docker images -aq执行的结果输出成一行
echo $(docker images -aq)	


sudo docker rmi `docker images -aq`		#批量删除镜像
#使用这个命令的风险：
#1. 导致容器无法启动
#2. 重建/重新拉取镜像耗时 （dockerhub）
#3. 可能不可逆 
```

### 镜像管理

```python
sudo docker commit  #把当前容器保存为镜像

#导出镜像
#这里test.tar只是一个tar文件的示例
sudo docker image save 镜像名:版本号 > 目录/test.tar

#导入镜像
sudo docker image load -i 目录/test.
```

```bash
操作步骤示例
启动一个基础容器并进入：

运行

sudo docker run -it --name test-container ubuntu:20.04 /bin/bash

在容器内进行修改（如安装 curl）：
运行

apt update && apt install -y curl
exit  # 退出容器

提交容器为新镜像：
运行

sudo docker commit -m "添加了curl工具" test-container ubuntu-with-curl:v1

验证新镜像：
运行

sudo docker images  # 查看是否生成 ubuntu-with-curl:v1
# 运行新镜像，检查 curl 是否存在
sudo docker run -it ubuntu-with-curl:v1 curl --version

```



## 二、容器

镜像通过docker run命令可以产生容器。
容器可以被理解为是一个正在运行的linux系统。
容器就可以被理解为：用镜像装好的一个系统。
对容器如何进行破坏，都不会影响原始镜像。

### 运行一个容器

sudo docker run 参数1 参数2... 镜像名:版本 容器启动后要执行的命令

如果容器内，什么事也没做，容器也会挂掉  ->   容器内必须有一个进程在容器的前台运行

```bash
#错误写法
sudo docker run ubuntu:24.04				#运行一个会挂掉的容器
#这个写法会产生多个独立的容器记录，因为容器内没有程序再跑
#每次调用docker run都会在主机上分配新的计算资源（CPU、内存等），如果频繁地创建新容器，则可能导致系统资源耗尽


sudo docker run -it --rm 镜像名 要执行的程序命令
#[注意]：‼️ 当我们运行一个容器的时候(sudo docker run )，如果对应的镜像不存在，会先帮我们自动下载镜像。
#-it参数：我们和这个容器要以交互的方式进行沟通，后面的bash可以不写，默认进行命令行程序
#--rm参数：容器一关闭立刻被自动删除

sudo docker run -it --rm ubuntu:24.04 bash				#以交互式的方式进入Ubuntu24.04的命令行


sudo docker run -dit --name 别名 镜像名 要执行的程序命令
#-dit 等同于-d -it
#-dit : 非常适合那些既需要长期稳定运作又可能偶尔需要用到手工干预的服务类应用部署场景
#-d   （detach）分离模式：后台运行一个容器命令
#--name   起别名

sudo docker run -dit --name pingBaidu ubuntu:24.04 ping baidu.com		
#让Ubuntu24.04运行ping百度，并在后台进行，这个容器起名为pingBaidu

sudo docker start 容器ID							#启动一个停止的容器
```

### 查看/进入容器

```bash
sudo docker container ls				#查看当前运行的容器
sudo docker ps -a						#查看所有容器
sudo docker logs 容器ID/容器名			 #查看容器日志
sudo docker logs -f 容器ID/容器名		 #刷新容器日志

#进入正在运行的容器空间，进行交互性操作
sudo docker exec -it 容器id bash
sudo docker attach 容器id  #这个操作退出的时候 会自动停止容器运行  慎用！！！

#查看容器的详细信息，返回JSON数组，里面保存了容器的版本号，创建时间等日期
sudo docker container inspect 容器ID
sudo docker inspect 容器ID

```

一、相同点

    前提条件一致：都要求容器处于运行状态（docker ps 能看到），否则会报错。
    交互能力：都能进入容器内部执行命令，与容器内的终端进行交互。

==二、核心区别（关键！==）
维度	docker attach <容器ID>	docker exec -it <容器ID> bash
关联的进程	直接连接到容器的主进程（容器启动时执行的命令，如 bash、nginx 等）。	会在容器内新建一个独立的进程（如 bash），与主进程无关。
退出的影响	如果通过 exit 退出，会导致容器的主进程终止，进而容器停止运行。	通过 exit 退出时，只是终止新建的 bash 进程，容器主进程不受影响，容器仍保持运行。
适用场景	适合查看主进程的输出（如日志），不适合日常操作（容易误停容器）。	推荐用于日常进入容器操作（如修改配置、执行命令），安全性更高。
是否需要指定命令	不需要，直接连接到主进程（主进程必须是交互式的，如 bash，否则可能无响应）。	必须指定要执行的命令（如 bash、sh），否则无法进入交互终端。

### 删除docker容器

```bash
sudo docker stop 容器id			#停止正在运行的容器

sudo docker rm -f 容器id			#删除某个容器，删除前必须先停止该容器运行
#-f 强制删除

sudo docker ps -aq  			#输出所有容器ID


#反引号是 命令替换（Command Substitution） 的语法，
#它的作用是：先执行反引号中的命令，然后把它的输出结果当作参数传给外层命令。
#$()与反引号作用等价
sudo docker rm `sudo docker ps -aq`					#反引号可以把sudo docker ps -aq的结果变成一行
sudo docker rm $(sudo docker ps -aq)
```

### 容器的端口映射

```bash
sudo docker run -d --name 容器名 -p 主机端口:镜像内的端口 镜像名
#-d :后台运行
#--name :给容器起名
#-p: 端口映射

sudo docker run -d --name my_nginx -p 85:80 nginx
#后台运行nginx,把nginx的80端口映射到85端口，之后可以通过85端口访问nginx，访问方式为localhost:85 或者 公网IP:85

浏览器 --> localhost:85  --> Docker映射 --> 容器内端口 nginx:80


sudo docker run -d --name 容器名 -P 镜像名
#-P: 大写P， 随机映射端口

sudo docker run -d --name my_nginx -P nginx 	#随机端口映射

sudo docker port 容器ID						#查看某个具体容器的端口映射情况

netstat -tunlp								 #查看主机占用的端口
```

### 容器提交

```bash
sudo docker commit 容器ID 新的镜像名		#容器提交
#可以在容器里面安装一些东西，比如nginx，alpine等，提交到本地镜像，之后如果再用此镜像运行容器，容器里就会有相应的nginx，alpine等程序了
```

### 数据卷共享 -- 目录映射

```python
#数据卷共享，本地的文件和容器内的文件映射，也就是更新容器内文件内容，主机内文件内容也随之更新；反之，主机内文件内容更新，容器内文件内容也会更新，即使容器关闭或者被删除，被共享的数据卷还是保存在了本地主机中
#容器内的数据不重要，本质是一个base image + 其他可运行的程序  -> 容器运行后的销毁很自然，只要数据保留在主机上，就可以接着通过数据卷共享去创建镜像
sudo docker run -it -v 本地文件夹路径:容器内的文件夹路径 镜像名 要执行的命令
#-it 交互式运行
#-v 数据卷共享，前提是本地文件夹路径是存在的，容器内的文件夹路径可以不存在，如果没有则自动创建

sudo docker run -it -v /usr/test:/data ubuntu bash
#-v 数据卷共享,前提是本机/usr/test有这个目录，共享本机/usr/test文件和镜像Ubuntu产生的容器里面的/data文件
# 交互式运行，并进入容器的命令行
```

总结：
镜像：  操作系统（和主机操作系统匹配）， 工程里的东西  环境变量
容器：  隔绝的环境，可以被停止，可以被重启；可以被看成运行的程序（进程）；  每一个容器都有自己的文件系统

## 三、Dockerfile: 构建属于自己的镜像

**Dockerfile 用于构建docker镜像，部署一个容器环境，这个环境可以自定义**

**Dockerfile相当于一个脚本，通过Dockerfile运行自己的指令，来构建软件依赖，文件依赖，存储等等**



**镜像是多层存储，每一层在前一层的基础上进行修改**

**容器也是多层存储，以镜像为基础层，在其基础上加一层作为容器运行时的存储层**

**Dockerfile：基于基础镜像，一次添加层，最终生成一个新的镜像**

### Dockerfile指令

```dockerfile
FROM 基础镜像（Base Image）

MAINTAINER 维护者信息 （可以没有）

WORKDIR 路径						#设置容器内的工作目录，类似于cd；

#COPY和ADD的作用是一样的，都是拷贝主机的文件到容器内
#但是COPY仅复制，ADD不仅会复制文件还会自动解压该文件
ADD 宿主机本地文件 镜像/容器内的文件
COPY 宿主机本地文件 镜像/容器内的文件


VOLUME 容器目录					  #声明挂载点，即要和主机共享的目录

EXPOSE 端口号                   #指定对外端口，在容器内暴露一个端口

ENV 环境变量					
#环境变量就像给程序贴上标签或配置说明，告诉程序在“什么环境”下运行；容器运行期间，这个变量始终有效

RUN 指令名称					#在构建镜像时执行,例如RUN apt update
CMD ["指令名称"]				#容器启动后要干的事
ENTRYPOINT 
#CMD的结果可能会被docker run覆盖掉，所以我们在使用date命令时可能看不到结果，而ENTRYPOINT执行的结果一定不会被覆盖
```

#### ① **COPY/ADD**

```dockerfile
#两者统一格式
ADD/COPY 宿主机本地文件 镜像/容器内的文件

#COPY指令：从宿主机复制文件/目录到新的一层镜像内
#可以保留源文件的元数据，如权限，访问修改时间等
#也可以通过模式匹配的方式对文件进行复制
COPY /demo/demo.txt /home/demo

COPY /demo/de*.txt /home/tes?.txt		#这里的*可匹配任意长度字符串，?只可匹配一个字符


#ADD的特性和COPY的三条特性基本一致，不过增加了一些功能
#ADD的源文件可以是一个URL，他会自动下载这个链接里的东西到指定目录
ADD http://www.baidu.com /app

#源文件也可以是一个tar压缩文件，它会自动解压缩该文件到指定目录
ADD *.tar /app
```

**Dockerfile官方更推荐使用COPY；ADD要用到复杂的功能时使用**

#### ②WORKDIR

```dockerfile
WORKDIR 路径						#设置容器内的工作目录，类似于cd；

#等价于在容器内执行 mkdir app && cd /app,后续所有指令（如COPY、RUN、CMD）的相对路径都以/app为基础
#如果容器内不存在该目录，会自动创建目录
WORKDIR /app
```

#### ③VOLUME

```dockerfile
VOLUME 容器目录						#声明容器和宿主机之间的共享目录（不负责挂载， docker run 时再挂载）

VOLUME ["/data"]
#表明/data是一个持久化的数据目录

#挂载方式有两种，1、-v参数 2、自动挂载
#1、-v 参数 指定了宿主机路径
docker run -v ./local/data:/data my_image	#把my_image的/data目录和主机的/local/data目录共享，也就是挂载

#2、自动挂载
docker run -it my_image			
#在运行my_image时没有指定-v参数，则docker会随机挂载到主机的某个目录下，通常是/var/lib/docker/volumes 下
```

**最后可以通过docker inspect 容器ID查看挂载情况**
**docker inspect返回的是一个JSON数组，其中Mounts参数记录了挂载的详细信息**
**以下是截取的docker inspect的结果**

```json
//运行容器时使用 -v 参数指定了宿主机路径
sudo docker run -v ~/demo:/demo alpine ash

     "Mounts": [
            {
                "Type": "bind",
                "Source": "/root/demo",
                "Destination": "/demo",
                "Mode": "",
                "RW": true,
                "Propagation": "rprivate"
            }
        ],

----------------------------------------------------------------------------------------------

//运行容器时没有使用 -v 参数指定
Dockerfile里面加VOLUME ["/data"]

        "Mounts": [
            {
                "Type": "volume",
                "Name": "7c6248bf9dc266365c345cdd8e11399b448604b5d14a64d66299c06b5b5f8424",
                "Source": "/var/lib/docker/volumes/7c6248bf9dc266365c345cdd8e11399b448604b5d14a64d66299c06b5b5f8424/_data",
                "Destination": "/data",
                "Driver": "local",
                "Mode": "",
                "RW": true,
                "Propagation": ""
            }
        ],
```

#### ④CMD

```dockerfile
#CMD 在容器内运行某个指令，启动程序，也代表该镜像在运行容器实例的时候，执行的具体参数
#容器不是虚拟机，对于容器的宿主机而言，容器是一个进程，既然是进程，那么容器在启动的时候需要指定些运行参数，这就是CMD指令的作用
#有的镜像会默认启动bash，比如Ubuntu镜像默认的CMD就是/bin/bash，所以在跑Ubuntu镜像的时候，可以不指定容器执行的命令
#即：sudo docker run -it ubuntu bash里面最后的bash可以省略

CMD ["参数1", "参数2"]
CMD ["cat", "/etc/lsb-release"]   #相当于在容器内执行cat /etc/lsb-release 文件中存储的是本机操作系统的信息

CMD ["/bin/bash"]                  #与docker run -it ubuntu /bin/bash等价，前提是此Dockerfile里有FROM ubuntu
```

#### ⑤RUN、CMD和ENTRYPOINT区别

```dockerfile
RUN 指令名称					#在构建镜像时执行,例如RUN apt update

CMD ["指令名称"]				#容器启动后要干的事

ENTRYPOINT ["指令名称"]
#CMD的结果可能会被docker run覆盖掉，所以我们在使用date命令时可能看不到结果，而ENTRYPOINT执行的结果一定不会被覆盖
#不仅如此，CMD还会成为ENTRYPOINT的参数


下面来说明这个 CMD 会成为 ENTRYPOINT 参数的机制：
----------------------------------------------------------------------------------------
sudo docker run -it --rm my_image:1.0 bash -> 程序会执行 date bash -> 报错 date: invalid date 'bash'

#my_image:1.0的Dockerfile如下
FROM Ubuntu:24.04
ENTRYPOINT ["date"]
#docker run [options] 镜像名 [命令]中的最后一个[命令]相当于Dockerfile的CMD ["命令"]
#例如
sudo docker run -it --rm my_image:1.0 bash -> 程序会执行 date bash -> 报错 date: invalid date 'bash'
#里面的bash就相当于 Dockerfile 里面的 CMD ["bash"]
#也就是说 Dockerfile里相当于以下三行
FROM Ubuntu:24.04
CMD ["bash"]
ENTRYPOINT ["date"]
#上面两行等价于 CMD ["date", "bash"]，这是由于Dockerfile中CMD会成为ENTRYPOINT的参数
#这样程序就会执行 date bash ，之后报错：bash为无效的date参数

--------------------------------------------------------------------------------------------
```

### 镜像构建

```dockerfile
sudo docker build -t 镜像名 路径		#构建一个镜像
#-t 为构建的镜像起个名
#路径: 表示在哪个路径搜寻Dockerfile

sudo docker build -t my_image /usr/test
```

### 自定义镜像push到dockerhub

```bash
#自定义的镜像要推送到dockerhub网站，要把镜像的名字改成 账户名/镜像名
#更改镜像名  ---> tag
sudo docker tag 镜像ID /账户名/新的镜像名
#更改镜像名之后镜像ID不变，又多了一个镜像

#先登录到dockerhub,需要外网，执行这条命令后按提示输入密码即可
sudo docker login -u 用户名

#push到dockerhub，需要访问外网
sudo docker push 账户名/新的镜像名
```

## 四、容器网络、多容器运行

**容器和主机之间、容器和容器之间默认不会进行网络互通，接下来看看怎么让它们进行网络互联？**

### 容器和主机进行网络互联

**我们通常不会让他们真的连接，而是利用一个端口打通两个计算机，即通过 【-p参数： 端口映射】进行互联**

```bash
-p 主机端口:容器端口								#端口映射，将主机端口和容器端口互联
#端口映射后可以访问主机的IP地址:主机端口 --> 就可以访问容器内的运行程序

sudo docker run -d -p 81:80 nginx			#指定端口映射(小写p)
#把主机的81端口和nginx的80端口连在一起，这样在本机的浏览器上访问localhost:85 就可以访问到容器内的nginx

sudo docker run -d --name 容器名 -P 镜像名					#随机端口映射(大写P)
```

### 容器和容器之间进行互联

#### ① docker中的网络情况

**查看本机中docker 的网络情况（可以将其假想成网卡）**

**电脑有三个网线插口**

**（1）桥接网络： 插完网线后能连上互联网**

**（2）主机网络： -p 主机端口：容器端口**

**（3） 不上网（有的时候需要隔绝容器和互联网）**

```bash
sudo docker network ls				#查看本机docker中的网络情况
结果如下：
NETWORK ID          NAME                DRIVER              SCOPE
17e324f45964        bridge              bridge               local   桥接网络，容器之间如果需要互联使用这种网络
6ed54d316334        host                host                 local   主机网络，容器和主机之间，类似于-p
7092879f2cc8        none                null                 local   容器不联网

```

**如果我们直接运行容器，这些容器默认都挂在bridge网络上。**

**挂在这个网络上容器的特点是：可以连通互联网 ping baidu.com，容器之间可以通过IP地址互相访问**

**但是不能通过ping 容器名字进行访问 --> ping 容器名字 -->  失败**

```bash
sudo docker network inspect bridge
#查看bridge这个网络上有几个容器，和他们的网络信息 --> 这个信息在返回的JSON文件中的Containers字段

#容器内查看IP地址
进入容器内 --> ip addr --> 会显示本容器的IP信息


sudo docker run -it --rm alpine ash								#运行并进入容器alpine，默认挂在bridge网络上
进入容器alpine内 --> ping baidu.com --> 可以ping通
#这个说明了挂在bridge网络上容器的特点是：可以连通互联网


#以下是实验过程
#alpine1 alpine2默认在docker的bridge网络上运行
sudo docker run -it --name alpine1 alpine ash			#alpine1的IP地址为172.10.0.3
sudo docker run -it --name alpine2 alpine ash			#alpine2的IP地址为172.10.0.4
进入容器alpine1内 -->
	 ping baidu.com --> 成功√
	 ping 172.10.0.4 --> 成功√
	 ping alpine2 --> 失败×
	 
进入容器alpine2内 -->
	 ping baidu.com --> 成功√
	 ping 172.10.0.3 --> 成功√
	 ping alpine1 --> 失败×
#这个实验说明了容器之间可以通过IP地址互相访问，但是不能通过--name名字进行访问
```

#### ②自定义桥接网络

*引言：上述运行起来的容器有一个局限，就是容器之间访问不能使用名字进行访问，这就导致了要记IP地址，而且IP地址会变，非常的不方便，相反，容器的名字一般是固定的，所以可以通过自定义的桥接网络，使得容器之间可以用名字进行访问*

*自己建立bridge网络的好处是：容器可以访问互联网，可以通过IP互联，也可以通过名字来进行访问**

```bash
sudo docker network create --driver bridge 网络名		#自定义桥接网络
sudo docker network inspect 网络名					    #查看自定义的网络下有几个运行的容器

#以下是实验过程
sudo docker network create --driver bridge alpine-net		#建立一个名叫alpine-net的网络
sudo docker network ls 										#查看当前网络，此时就是4个网络了（原先的3个+自定义的1个）

#通过自定义的桥接网络来运行两个容器
#--network 网络名： 将容器挂载到我们自己建立的网络上
sudo docker run -it --name alpine1 --network alpine-net alpine ash		#alpine1的IP地址为172.10.0.3
sudo docker run -it --name alpine2 --network alpine-net alpine ash		#alpine2的IP地址为172.10.0.4
进入容器alpine1内 -->
	ping baidu.com --> 成功√
	ping 172.10.0.4 --> 成功√
	ping alpine2 -->  成功 --- √√√

进入容器alpine2内 -->
	ping baidu.com --> 成功√
	ping 172.10.0.3 --> 成功√
	ping alpine1 --> 成功 --- √√√
#这个实验说明了：挂载到自己建立的网络上的容器之间，互相可以ping通
```

### 多容器运行

```bash
sudo docker compose up -d
#同时启动多个容器，并将它们互联（创建了一个bridge网络）, -d 后台运行
#所有启动的容器都是基于创建的桥接模式网络运行 --> 容器之间可以通过名字请求到对方

sudo docker compose down  		#停掉多个容器
```

**sudo docker compose up --> 在执行这个命令的目录下，有一个文件（格式为YAML），这个文件在描述多个容器怎么组织，每个容器的具体信息是什么样的，比如此容器基于的镜像，端口等等信息。**

**下面是多容器运行的实验：**

**a. 先拉两个有用的镜像**

```bash
#python环境（运行python的代码）
#在线的 代码编辑 + 运行的环境 专用于做数据分析，科学计算，机器学习/深度学习
sudo docker pull jupyter/scipy-notebook:latest

sudo docker pull python:3.9-slim			#迷你的python
```

**b.  准备一个目录结构**

***cd ~ && mkdir test && cd test && mkdir workspace***

**在~/test里面创建并编辑一个YAML文件：nano  docker-compose.yml ， 这个文件名必须叫docker-compose.yml**

```bash
services: 						#容器/服务
  jupyter:
    image: jupyter/scipy-notebook:latest  # Jupyter Notebook
    container_name: jupyter_notebook			#容器名，可自己指定
    ports:
      - "8888:8888"								#端口映射 相当于-p 8888:8888 jupyter/scipy-notebook:latest
    volumes:
      - ./workspace:/home/jovyan/work  			#共享目录,卷挂载
    environment:
      - JUPYTER_ENABLE_LAB=yes
    command: start-notebook.sh --NotebookApp.token=''

  api:
    image: python:3.9-slim  					# 轻量级 Python
    container_name: fastapi_server				#容器名，可自己指定
    ports:
      - "8000:8000"								#端口映射 相当于-p 8000:8000 python:3.9-slim
    volumes:
      - ./workspace:/app  						# 共享目录，FastAPI 可以访问 Jupyter 代码
    working_dir: /app
    command: >
      sh -c "pip install -i https://pypi.tuna.tsinghua.edu.cn/simple fastapi uvicorn && uvicorn main:app --host 0.0.0.0 --port 8000 --reload"
```

**c. 在workspace下建立文件main.py**

**workspace：也就是两个容器的共享目录**

```bash
# 在 workspace/main.py 里写入以下代码
from fastapi import FastAPI

app = FastAPI()

@app.get("/")						#请求路径 
def home():
    return {"message": "FastAPI is running!"}

@app.get("/predict/{x}")			#请求路径 
def predict(x: float):
    return {"input": x, "prediction": x * 2} 
    
```

**d. 在 ~/test 目录下运行sudo docker compose up  构建多个容器**

​        ***这里要说明一点的是，此前步骤中没有创建网络的语句，也就是sudo docker network create ,但在查看网络的时候会多出一个网络，也就是说在sudo docker compose up时，自动构建了一个bridge网络，从而使 ~/test 目录下的容器能互联***

**测试<u>http:// 公网IP:端口号</u> 或者 <u>http:// localhost: 端口号</u>**

以下假设本机公网IP为172.10.0.123

*浏览器输入 -->  http://localhost:8000 或  http://172.10.0.123:8000 --> 页面显示 {"message": "FastAPI is running!"}*

*浏览器输入 --> http://localhost:8000/predict/2 或 http://172.10.0.123:8000/predict/2 --> 页面显示 {"input": 2.0, "prediction": 4.0}*

*浏览器输入 --> http://localhost:8888 或 http://172.10.0.123:8888 --> 页面会显示jupyter notebook的主页* 

**e.  jupyter notebook 可以和 python的fast-api服务器做网络通信**

***（1）jupyter notebook  --> terminal --> ping api -->ping通  此处的api为步骤 b 中YAML文件中的api服务***



***（2）jupyter notebooke --> File --> 新建一个 jupyter notebook --> 在格子里输入如下python代码***

```python
import requests

# FastAPI 的服务地址（使用容器名 "api"）
base_url = "http://api:8000"

# 调用根路径
#相当于在浏览器里请求 http://api:8000/
r1 = requests.get(f"{base_url}/")
print("GET /:", r1.json())

# 调用 /predict 接口
#相当于在浏览器里请求 http://api:8000/predict/10
x = 10
r2 = requests.get(f"{base_url}/predict/{x}")
print(f"GET /predict/{x}:", r2.json())
```

***shift + enter 运行此代码  结果如下***

```css
GET /: {'message': 'FastAPI is running!'}
GET /predict/10: {'input': 10.0, 'prediction': 20.0}
```

**f . 回到 ~/test 目录下输入sudo docker compose down 结束容器并删除，此时基于compose构建的网络也被删除掉了**

# PYTHON

## 面向过程

### 1.数据类型：以下每一个都是class，除了bool派生自int，其余都是派生自object

#### 1.1数值类型

：int，float，complex，bool（int）

==运算：==

所有数值类型都允许的运算：+ - * / // % **

位运算（只允许int、bool类型的运算）：&（和）   |（或）  ^（异或）  ~ （取反）  <<（左移）   >>（右移）

int

0b1010(二进制), 0o16（八进制） ,0xABCE（十六进制）

核心结论：
==0b、0o、0x 是 Python 中二进制、八进制、十六进制的前缀标记，用于区分不同进制的整数写法==。
无论用哪种进制表示，最终都会被解析为十进制整数（int 类型），可以正常参与 +、-、* 等数值运算，以及 &、|、<< 等位运算（因为位运算仅支持 int 类型）。
这种多进制表示法在底层编程（如位运算、硬件交互）中非常常用，例如用十六进制表示内存地址，用二进制表示位掩码等。

float

浮点数，特点是用CPU中的运算器直接算（速度快），但是精度有缺失，比如0.1+0.2结果是0.300000000000000004

bool

布尔进行算术运算的时候会变成int，即1和0

complex

复数里用j表示虚数单位（数学里是i）

常见的复数写法：1+2j，3j，-3j

j=‘ hello’

print（3j）没问题，3j是一个复数，不受之前j的影响

#### 1.2序列类型

：str（字符串），bytes（字节串），bytearray（字节数组），list（列表），tuple（元组），range（范围）

三、共同特性（序列类型的通用操作）

所有序列都支持以下操作：解包

1. **索引访问**：`seq[index]`（如 `s[0]`、`lst[2]`）。
2. **切片**：`seq[start:end:step]`（如 `s[1:3]`、`t[::2]`）。
3. **迭代**：`for item in seq`（遍历所有元素）。
4. **长度计算**：`len(seq)`（获取元素个数）。
5. **成员判断**：`item in seq`（判断元素是否存在）。

四、典型用途总结

| 类型        | 可变性 | 元素类型      | 典型用途                         |
| ----------- | ------ | ------------- | -------------------------------- |
| `str`       | 不可变 | Unicode 字符  | 文本处理、字符串拼接             |
| `bytes`     | 不可变 | 字节（0-255） | 二进制数据传输（如文件、网络）   |
| `bytearray` | 可变   | 字节（0-255） | 动态修改二进制数据（如加密解密） |
| `list`      | 可变   | 任意类型      | 动态存储数据、频繁增删元素       |
| `tuple`     | 不可变 | 任意类型      | 存储固定数据（如坐标、配置项）   |
| `range`     | 不可变 | 整数          | 生成规律整数序列（如循环计数）   |

同时所有的序列类型都支持使用*数字来进行重复，+进行拼接，in 进行判断、len（）求长度

##### 1.2.2字符串

str是不可变的文本unicode字符串。可以用单引号，双引号或者三引号。重点复习f开头的格式化字符串，r开头原始串，转义字符

bytes和bytearray是二进制字符串。bytes不可变，bytearray可变，多用于处理图片，声音，视频等（也可以处理文本）。注意这两种类型的创建，bytearray如何就地修改？

==字符串的常见方法，注意字符串不可变的情况下，所有方法都返回新字符串，不会就地修改==

split / join / replace / strip / find / startwith / endswith / partition 等

1. ==`split(sep=None, maxsplit=-1)`==

**作用**：==按指定分隔符分割字符串，返回一个列表==。

- `sep`：分隔符（默认按空白字符分割，包括空格、换行`\n`、制表符`\t`等）。
- `maxsplit`：最大分割次数（默认 `-1` 表示全部分割）。

**示例**：

python

运行

```python
s = "hello world python"
print(s.split())  # 无参数，按空白分割 → ['hello', 'world', 'python']
print(s.split(" "))  # 按空格分割 → ['hello', 'world', 'python']
print(s.split(" ", 1))  # 最多分割1次 → ['hello', 'world python']
```

2. `join(iterable)`

**作用**：==将可迭代对象（如列表、元组）中的字符串用当前字符串拼接，返回新字符串==。

- 注意：==可迭代对象中的元素必须是字符串，否则报错==。

**示例**：

python

运行

```python
lst = ["hello", "world", "python"]
print(" ".join(lst))  # 用空格拼接 → "hello world python"
print("-".join(lst))  # 用横杠拼接 → "hello-world-python"
```

3. `replace(old, new, count=-1)`

**作用**：==将字符串中的 `old` 子串替换为 `new` 子串，返回新字符串===。

- `count`：替换次数（默认 `-1` 表示全部替换）。

**示例**：

python

运行

```python
s = "abacaba"
print(s.replace("a", "x"))  # 全部替换 → "xbxcxbx"
print(s.replace("a", "x", 2))  # 只替换前2个 → "xbxcaba"
```

4. `strip(chars=None)`

**作用**：==移除字符串**首尾**的指定字符（默认移除空白字符：空格、`\n`、`\t` 等）==。

- ==`lstrip()`：只移除左侧字符；`rstrip()`：只移除右侧字符==。

**示例**：

python

运行

```python
s = "  hello world  \n"
print(s.strip())  # 移除首尾空白 → "hello world"

s2 = "###hello###"
print(s2.strip("#"))  # 移除首尾# → "hello"
print(s2.lstrip("#"))  # 只移除左侧# → "hello###"
```

5. `find(sub, start=0, end=None)`

**作用**：查找子串 `sub` 在字符串中首次出现的索引，找不到返回 `-1`。

- `start`/`end`：查找的起始 / 结束位置（左闭右开）。
- 类似方法：`rfind(sub)` 从右侧开始查找首次出现的索引。

**示例**：

python

运行

```python
s = "hello world"
print(s.find("o"))  # 首次出现"o"的索引 → 4
print(s.find("o", 5))  # 从索引5开始查找 → 7（"world"中的"o"）
print(s.find("x"))  # 找不到 → -1
```

6. `startswith(prefix, start=0, end=None)`

**作用**：==判断字符串是否以 `prefix` 子串开头，返回 `True`/`False`==。

**示例**：

python

运行

```python
s = "hello world"
print(s.startswith("hello"))  # 以"hello"开头 → True
print(s.startswith("world", 6))  # 从索引6开始，是否以"world"开头 → True
```

7. `endswith(suffix, start=0, end=None)`

**作用**：==判断字符串是否以 `suffix` 子串结尾，返回 `True`/`False`==。

**示例**：

python

运行

```python
s = "hello world"
print(s.endswith("world"))  # 以"world"结尾 → True
print(s.endswith("llo", 0, 5))  # 索引0-5的子串"hello"是否以"llo"结尾 → True
```

8. `partition(sep)`

**作用**：==按 `sep` 第一次出现的位置分割字符串，返回一个元组 `(前缀, sep, 后缀)`==。

- 若 `sep` 不存在，返回 `(原字符串, "", "")`。
- 类似方法：`rpartition(sep)` 从右侧按 `sep` 第一次出现的位置分割。

**示例**：

python

运行

```python
s = "hello-world-python"
print(s.partition("-"))  # 按第一个"-"分割 → ("hello", "-", "world-python")
print(s.rpartition("-"))  # 按最后一个"-"分割 → ("hello-world", "-", "python")
```

##### 面试常考

s=" 你好"

b=s.encode（'utf-8'）# 编码为二进制 #b' \xe4\xbd\xa0.....'

s2 =b.decode("utf-8")# "你好"

##### 1.2.3 list

修改和切片修改：

l=[1,2,3,4,5,]

l[0]=100

print(l)

l[2:4]=["a","b","c","d"]   # [100, 2, 'a', 'b', 'c', 'd', 5]

print(l)

复习列表的常见方法append等等

==面试常考==

l=[4,56,1,3,59,1]

print(l.sort)  #None

print(l)#==此时l有序，sort是就地排序   改变的是l==

l1=[4,56,1,3,59,1]

print(sorted(l1))

print(l1)#sorted返回新列表，原始列表不变

推导式

print([x+1 for x in [1,2,3]])

##### 1.2.4 tuple 不可修改

注意一个元素的写法（1，）

t=（1，（2，3）），[4,5], { "a":1,"b:2},"hello")

t[2] [0]=100

t[2] ["a"]=100

print(t)

t[2]=(100,100)#报错

通过上面的例子，我们可以把元组想象成地址的集合，地址不能变，但是地址里面的内容可以变

t1=1; t2 =(2,3);t3=[4,5];t4={"a":1,"b":2}:t5="hello"

t=(t1,t2,t3,t4,t5)

def  f ():

x=1; y="hello"

return x,y #所谓的返回值其实是返回了一个于元组

print（f（））#（1，"hello"）

元组的常见方法

##### 1.2.5 range 惰性序列

不存储完整的列表，而是在使用的时候才出现。

r=range（2，10，2）

print（r）#range（2，10，2）这个结果体现它是惰性的

print（6 in r）#Ture 虽range是惰性的，但是元素判断还是成立

#### 1.3集合类型

set可变，frozenset不可变

常见面试问用途：去重，循环尽管向集合中放元素即可，重复的自然消失

集合运算
	A = {1, 2, 3}
	B = {3, 4, 5}
	print(A | B)  # 并集 {1, 2, 3, 4, 5}
	print(A & B)  # 交集 {3}
	print(A - B)  # 差集 {1, 2}
	print(A ^ B)  # 对称差 {1, 2, 4, 5}

 {(1,3,[1] ),2}

集合的成员要求是可以哈希的-不可变的都是可哈希的。这是用来保证集合元素不会重复的手段。

哈希是一个数，任何元素都要求哈希后放入集合。集合判断元素是否重复只看他们的哈希值是否相同，不看其他。

##### 1.3.1 set

​	常用方法：add / remove / discard / pop / clear / update / issubset / issuperset / isdisjoint。

```python
1. add()：向集合添加单个元素（若元素已存在则不重复添加）
python
运行

s = {1, 2, 3}
s.add(4)  # 添加元素 4
s.add(2)  # 2 已存在，不做任何操作
print(s)  # 输出：{1, 2, 3, 4}

2. remove()：删除集合中的指定元素（若元素不存在则报错）
python
运行

s = {1, 2, 3}
s.remove(2)  # 删除元素 2
print(s)     # 输出：{1, 3}

s.remove(4)  # 报错：KeyError: 4（4 不在集合中）

3. discard()：删除集合中的指定元素（若元素不存在则不报错）
python
运行

s = {1, 2, 3}
s.discard(2)  # 删除元素 2
print(s)      # 输出：{1, 3}

s.discard(4)  # 4 不存在，不报错，集合不变
print(s)      # 输出：{1, 3}

4. pop()：随机删除并返回集合中的一个元素（空集合调用会报错）
python
运行

s = {1, 2, 3}
elem = s.pop()  # 随机删除一个元素（如 1）
print(elem)     # 输出：1（结果可能因环境不同而变化）
print(s)        # 输出：{2, 3}

5. clear()：清空集合中的所有元素
python
运行

s = {1, 2, 3}
s.clear()  # 清空集合
print(s)   # 输出：set()（空集合）

6. update()：将另一个可迭代对象（如列表、集合）的元素添加到当前集合
python
运行

s = {1, 2, 3}
s.update([3, 4, 5])  # 添加列表中的元素（去重）
print(s)             # 输出：{1, 2, 3, 4, 5}

s.update({5, 6, 7})  # 添加集合中的元素（去重）
print(s)             # 输出：{1, 2, 3, 4, 5, 6, 7}

7. issubset()：判断当前集合是否是另一个集合的子集（所有元素都包含在另一个集合中）
python
运行

a = {1, 2}
b = {1, 2, 3}
print(a.issubset(b))  # 输出：True（a 的元素都在 b 中）
print(b.issubset(a))  # 输出：False（b 有元素不在 a 中）

8. issuperset()：判断当前集合是否是另一个集合的超集（包含另一个集合的所有元素）
python
运行

a = {1, 2, 3}
b = {1, 2}
print(a.issuperset(b))  # 输出：True（a 包含 b 的所有元素）
print(b.issuperset(a))  # 输出：False（b 不包含 a 的所有元素）

9. isdisjoint()：判断两个集合是否 “不相交”（没有共同元素）
python
运行

a = {1, 2}
b = {3, 4}
c = {2, 3}

print(a.isdisjoint(b))  # 输出：True（a 和 b 没有共同元素）
print(a.isdisjoint(c))  # 输出：False（a 和 c 有共同元素 2）

这些方法覆盖了集合的基本操作和关系判断，灵活使用可高效处理去重、交集、子集等场景
```



##### 1.3.2 frozenset

 是不可变的集合，因此：
创建后内容不可修改（无 .add()、.remove() 等）。
可作为字典的键: frozenset不可变，可哈希，所以可以做为键
可放入其他集合: 

```python
A = frozenset({1, 2, 3})  # (1,2,3)、[1,2,3]也可以
B = frozenset({3, 4}) 
print(A | B)  # frozenset({1, 2, 3, 4})  bing
print(A & B)  # frozenset({3})          交集
print(A ^ B)  # frozenset({1, 2, 4})   对称集
```

#### 1.4字典/映射类型：map

字典的键必须是可哈希的，不允许重复。

字典对键的要求和set其实是一样的。

字典没有下标，一切都是按照键来操作。字典在3.7之后可以保持插入顺序，但是不会排序

```python
d = {'a': 1, 'b': 2}
print(d['a'])          # 1（不存在会 KeyError）
print(d.get('x', 0))   # 0（安全）

print(d.update({'b':20, 'c':3}))  # None，就地改，不产生新字典
print(d) # {'a': 1, 'b': 20, 'c': 3}

print(d.setdefault('k', []).append(1))  # None
print(d) # {'a': 1, 'b': 20, 'c': 3, 'k': [1]}

d['z'] = [2]
print(d) # {'a': 1, 'b': 20, 'c': 3, 'k': [1], 'z': 2}

d | {"d":4}    # 3.9之后允许字典合并（生成新字典）
d |= {"e":5}   # 就地合并
```


```python
重要: 
d = {'a': 1, 'b': 2}
print(d.keys())    # dict_keys(['a', 'b'])
print(d.values())  # dict_values([1, 2])
print(d.items())   # dict_items([('a', 1), ('b', 2)])
print(list(d.keys()))  # ['a', 'b']

上面的keys、values、items是动态视图（与字典实时联动）
d = {'a': 1, 'b': 2}
keys = d.keys()
print(keys)  # dict_keys(['a', 'b'])
d.update({'c': 3, 'a': 1000})
print(keys)  # dict_keys(['a', 'b', 'c'])
```


```python
字典推导式：{k: v for k, v in d.items()}
```

#### 1.5 NoneType：它的表现是None

NoneType是一个独立类型，它唯一的值就是None
比如参数的默认值，函数的返回值，类型的声明

```python
def f(a=None) -> None:
    print(a)
    return None  # 可以省略

print(f())
```

#### 1.6 生成器和推导式	

```python

[x+1 for x in range(5)]		# 推导式产生列表[1, 2, 3, 4, 5]
{x+1 for x in range(5)}		# 推导式产生集合{1, 2, 3, 4, 5}
{x:x+1 for x in range(5)}	# 推导式产生字典{0: 1, 1: 2, 2: 3, 3: 4, 4: 5}

(x+1 for x in range(5))	    
# ‼️不是推导式产生元组，结果是生成器<generator object <genexpr> at 0x100e75ff0>
# 如果我非要推导式产生元组，只能产生list后再转换，比如tuple([x+1 for x in range(5)])
# 生成器如何使用呢？
g = (x+1 for x in range(5))	
next(g) # 1	
```

‼️如何选择？==如果一次遍历生成器优先，效率高，速度快。如果要反复使用/切片等操作就推导式==。

#### 1.7 顶层函数查询和常见函数 

​	import builtins  # Python会自动导入这个模块
​	dir(builtins)

```python
结果一般分为几个部分：异常类、双下划线开头和结尾的是内置标识符、值常量和函数

1.7.1 异常类——略

1.7.2 内置标识符
• __name__			类型：str，		含义：当前模块名；在主模块中是 '__main__'
print(__name__)
if __name__ == "__main__":
    print("我是在主程序中运行")

• __doc__			类型：str，		含义：当前模块的文档字符串
"""这是模块文档"""
def add(x, y):
    """返回x与y的和"""
    return x + y

print(__doc__)       # 输出：这是模块文档
print(add.__doc__)   # 输出：返回x与y的和
```


```python
• __package__		类型：str，		含义：当前模块所属包名
# 在包结构 mypkg/
# ├── __init__.py
# └── mod.py

# mod.py 中：
print(__package__)

• __loader__		类型：loader，	含义：用于加载模块的对象
• __spec__			类型：ModuleSpec	含义：模块规范描述对象
• __build_class__	类型：内置函数		含义：用于创建类定义时调用（编译器内部使用）
```


```python
• __debug__			类型：bool 		含义：是否开启assert检查；python -O启动时为False
print(__debug__)  	# 默认是True
```

##### 1.7.3 值常量

​	• True, False, None，NotImplemented，Ellipsis
​	

	• NotImplemented是一个特殊的单例值，用于二元运算符或比较方法中。表示当前操作不支持这个类型组合——不是没实现函数，而是告诉Python去尝试反向操作。
	class A:
	    def __eq__(self, other):
	        if isinstance(other, A):
	            return True
	        return NotImplemented
	
	class B:
	    pass
	
	print(A() == A())   # True
	print(A() == B())   # False （因为A返回NotImplemented，Python尝试B.__eq__，也不行，于是返回False）
	
	• Ellipsis 是一个内置常量对象（类型是ellipsis），字面量写法是...。主要用于：
	多维数组/切片（尤其是 NumPy、Pandas）
	占位符或未实现功能的标记
	def future_feature():
		...

##### 1.7.4 内置函数/类

	• 数值与类型转换：abs, int, float, complex, round, divmod, pow, bool, bytes, bytearray, memoryview
	• 序列与迭代：len, range, enumerate, zip, reversed, sorted, sum, max, min, all, any
	• 容器与类型构造器：list, tuple, dict, set, frozenset, str, slice, object
	
	• 反射与属性操作：getattr, setattr, hasattr, delattr, vars, dir, globals, locals, id, type, isinstance, issubclass, callable, super, property, classmethod, staticmethod
	
	• 输入输出与执行：print, input, open, eval, exec, compile, breakpoint, help, exit, quit
	• 函数式与迭代器工具：map, filter, next, iter, aiter, anext
	• 字符串与编码：chr, ord, ascii, format, hex, oct, bin
	• 版权与版本信息：copyright, credits, license仅在交互解释器中有效。
	
	考试重点：chr, ord

### 2.循环（if，match，while）

### 3.函数/参数

#### 3.1 传参数

‼️==Python的变量里放的都是地址==。
‼️==Python的参数传递都是传递地址的副本（拷贝地址一份进去函数里==）
‼️==在函数中修改地址对象的时候，如果这个对象是可变的就直接修改，如果是不可变对象则创建新对象==。

例子1: 传地址副本，但是这个地址里是不可变对象
def f(i): # ‼️ 此处的i收到的是3c3dce78
 i += 1  # ‼️ i中的是一个int，即不可变对象，此时创建一个新对象101，将其地址放入函数内部的i中
 print('函数里面的i是:', i)

i = 100  # 假设100的地址是3c3dce78
print('函数外面的i是:', i)
f(i)  # ‼️此处传递的是地址的副本
print('函数外面的i是:', i)

例子2: 传地址副本，但是这个地址里是可变对象
def f(l):
    l[0] = 4  # ‼️==因为l是可变对象，Python对其直接修改==
    l[1] = 5
    l[2] = 6
    print('函数里面的l是:', l)

l = [1, 2, 3,]
print('函数外面的l是:', l)
f(l)
print('函数外面的l是:', l)

例子3: 传地址副本，更像例子1，我等于直接创建了一个新对象给了l
==核心原因是函数内部对参数 l 进行了 “重新赋值”，而非修改原列表对象==
def f(l):
    l = [4, 5, 6]
    print('函数里面的l是:', l)

l = [1, 2, 3,]
print('函数外面的l是:', l)
f(l)
print('函数外面的l是:', l)

#### 3.2 函数参数的各种形态

例子1.==参数按位置和按名字传递，以及参数的默认值==
def f(x, y=2, z=3):
    print(x, y, z)

f(1)
f(4, 5)      # x=4， y=5
f(4, y=5) 
f(4, z=6)     
f(z=6, 4)    # ‼️错误：==在一个既有名字也按顺序的参数传递时，应该先按顺序给定参数的值==
f(z=6, x=4)

def f(x=1, y, z=3):    # 错误：==一旦函数的参数有名字和默认值之后，就不再允许出现按位置赋值的参数了==
    ...
‼️==我们自己写函数的时候，要么都用按名字，要么都用按顺序，不要混着来==。





例子2. ==可变数量的参数，用*表示，它‼️实际上就是一个元组
def f(*==args):   
    print(args)

f()                   # 结果是()
f(1)                  # 结果是(1, )
f(1, 2, 3)            # 结果是(1, 2, 3)
f((1, 2, 3))          # 结果是((1, 2, 3), )

例子3. ==按名字传递，用**表示，它实‼️际上就是一个字典
def f(**==args): 
	print(args)

f()                  # 结果是{}
f(x=1, y=2)          # 结果是{'x': 1, 'y': 2}





例子4. ==多种参数写在一起的规则==
def f(x, y=2, *args, **args1): print(x, y, args, args1)

def g(x, y=2, **args1, *args): ...  # 错误的，**必须出现在最后的位置

def h(x, *args, y=2): ...  # 正确的，*的位置没有要求



解包：

```python
例子5. 调用函数时的*和**
def f(*args, **args1): 
    print(args, args1)
f()                                 # () {}

f(1, 2, 3, x=1, y=2)                # (1, 2, 3) {'x': 1, 'y': 2}

f((), {'x': 1, 'y': 2})
# ⚠️args是((), {'x': 1, 'y': 2})
# ⚠️**args1是{}


f(*(1, 2, 3), **{'x': 1, 'y': 2})   # (1, 2, 3) {'x': 1, 'y': 2}
# 直接传一个元组和字典需要在前面加*和**
```



例子6. 单独的星号
==单独的星号表示这个星号后面的所有参数都必须通过名字传递，单独的*后不允许再出现*和**==
def f(x, *, y, z = 1): 
    print(x, y, z)    # 函数f只有三个参数，即x，y和z
f(1, y=2, z=3) 


def f(x, **):...  # Python中暂时没有单独的两个**，这是错误的

#### 3.3作用域

==作用域：一个变量起作用的范围==

python将一个变量名被赋值的位置关联到一个命名空间上。一个命名空间里面不能有2个同名变量

每一个函数默认都有自己的命名空间，我们的交互式终端也有一个默认的命名空间被称为__main__

在每一个模块中定义的变量被称为全局变量，具有全局作用域。

python存在一个内置作用域，这个作用于也是一个模块，叫做builtins

#### LEGB规则

python遇到一个变量后，会按照LEGB顺序进行变量查找。

==L （Local）表示局部作用域==

==E （Enclosing）表示L外层的作用域：函数套函数/函数套lambda==，比如

def  f（）：

​		i =1   #这个i对于f来说就是局部作用域

​		def  g（）：

​				print（i）#这个i对于g来说就是外层作用域

==G （Global）表示全局作用域==

B（Built-in）表示内置作用域：在模块中预先定义好的一些名称，比如open，len等等



==global：在一个函数内部去访问外部作用域中的变量，global后面可以跟上做个变量，彼此之间用逗号分开==。

==我们可以将global关键字后的变量理解为他们被映射到了整个模块作用域中==

==判断一个代码是否会出错，就是看一个命名空间中是否绑定了两个同名的变量==

例子1：

```python
X = 38
def func():
    X = 99     # 创建新的局部变量
    global X   # 引入全局变量到func中，但是此时已经有局部X了，违反规则，所以报错
    print('内部', X)

func()
print('外部', X)



X = 38
def func():
    global X   # 引入全局变量到func中
    print('内部', X)
    X = 99  # 此时不是创建新变量，而是给引入的全局变量赋值

func()
print('外部', X)
```

==nonlocal语句==

==global实际上是全局作用域（模块作用域），但是nonlocal一般只用于外层嵌套作用域==。

==global可以在模块和函数作用域中书写，但是nonlocal只能在函数作用域中书学==。

==global后面的变量是可以暂时未定义的，但是nonlocal后面的变量必须在外层作用域中已经存在==。

def outer(x):

​	out=x

​	def inner(y):

​			nonlocal out   #nonlocal表示我要用一个外层作用域的变量

​			print（out）  #此处体现nonlocal可以访问外层作用域中的变量out

​			 out=y             #此处体现了nonlocal可以修改外层作用域中的变量out

​			print（out）

​		return inner

f = outer（1）

f（2）

#### 3.4闭包

==闭包三要素-必须同时满足，缺一不可==
	函数被嵌套定义，一个def中包含另一个def
	内部函数引用了外部函数的局部变量/参数。
	外部函数返回了内部函数

```python
def make_adder(base):
    def add(x):
        return base + x
    return add

add10 = make_adder(10)  # 此处闭包已经发生了，将base=10闭包到内部的add函数中
add4 = make_adder(4)
print(add10(3))  # 此处闭包完整了，闭的是base这个10
print(add4(3))
```

==只要闭包对象（返回的内部函数）仍被引用，外层环境就不会被回收。
小心创建大量闭包或捕获大对象导致内存驻留==。

```python
def make_adder(base):
	large = Large() # 假设Large是一个非常大的类
	  def add(x):
	  	return base + x
	 return add
```

#### 3.5lambda

lambda是一个有返回结果的匿名函数的简化写法

语法

变量 = lambda 形参列表: 单个表达式
形式参数就是函数中的形式参数，表达式一定会产生一个结果。

add = lambda a, b: a + b

等价于：

def add_def(a, b):
    return a + b

使用lambda和使用函数是没有区别的    

sum = add(1, 2)
print(add(1, 2))

==只有单个表达式（不能写语句、赋值、return）。立即返回表达式的值==。
==不支持多语句、类型注解、复杂控制流；复杂逻辑请改用def==。
==不要滥用：过多嵌套lambda降低可读性==

### 5.可迭代对象和迭代器

```python
l = ['aaa','bbb','ccc']     # l是可迭代对象
it1 = iter(l)   # 利用iter方法从可迭代对象l上获得迭代器it1
it2 = iter(l)   # 利用iter方法从可迭代对象l上又获得了一个迭代器it2

print(next(it1))
print(next(it1))
print(next(it2))
print(next(it1))
```

==可迭代对象Iterable==：	返回迭代器，只需要==实现__iter__()方法==
==迭代器Iterator==：		一次性、惰性地产出元素的对象，==要求实现了__iter__()和__next()__方法==

‼️比如：
list就是一个可迭代对象（因为它里面有一个__iter__方法）。
之所以要实现__iter__方法，是因为我们可以通过iter(可迭代对象)来获得一个迭代器。
l = [12,3]
it = iter(l)  # 自动调用__iter__方法，得到一个迭代器存入变量it.

为什么用迭代器？
节省内存：不一次性加载所有数据，假设一个列表很长，我们可以next一个一个取出来。
惰性计算：按需生成数据。
通用性强：任何可迭代对象都可以用for循环遍历。



    class CountDownIterable:  # 可迭代对象
        """可迭代对象只要求实现iter，返回一个新创建的迭代器"""
        def __init__(self, start):
            self.start = start
    def __iter__(self):  # 可迭代对象的iter方法应该返回一个全新的迭代器
        return CountDown(self.start)

```python
class CountDown:
    """迭代器要求实现iter和next，next返回迭代器的下一个元素，iter返回自身"""
    def __init__(self, start):
        self.current = start
    def __iter__(self):  
        return self
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

c = CountDownIterable(5)
it1 = iter(c)
it2 = iter(c)
print(next(it1))
print(next(it2))
```



```python
class CountDown:  # 相当于系统中的<class 'list_iterator'>
	"""自定义迭代器"""
    def __init__(self, start):
        self.current = start
    def __iter__(self):
        return self             # 迭代器需返回自身
    def __next__(self):
        if self.current <= 0:
            raise StopIteration
        self.current -= 1
        return self.current + 1

class CountDownIterable:   # 相当于list，也是一个迭代器对象
	"""自定义可迭代对象：每次调用iter()时返回一个新的CountDown迭代器"""
    def __init__(self, start):
        self.start = start

    def __iter__(self):
        return CountDown(self.start)

# 用户自己用的时候，用可迭代对象就可以了
c = CountDownIterable(3)
it1 = iter(c)
it2 = iter(c)
print(next(it1), next(it1),next(it2))


与系统中自带的进行比较
l = ['aa', 'bb', 'cc']  # list就是可迭代对象
it1 = iter(l)  # 在l上获得一个迭代器
print(next(it1), n))
it2 = iter(l)  # 在l上获得另一个迭代器
print(next(it2))

it3 = iter(it1)  # 因为迭代器的__iter__应该返回其自身，所以it3就是it1
print(next(it3))  # 结果是cc
# ‼️可迭代对象每次iter都会得到新的迭代器——为了迭代器彼此之间互不干扰
# ‼️迭代器的iter应该返回其自身——为了迭代的连续性
```

#### 生成器——Generator简化迭代器编写

```python
def countdown(n):
    while n > 0:
        yield n    	# yield是生成器的典型标志，表示生成了一个内容
        n -= 1
        
c = countdown(3)   	# 有了生成器语法，就可以省略__iter__和__next__
it = iter(c)  		# iter其实是多余的
print(next(it))
print(next(it))
print(next(it))
```

#### yield form语句

在一个生成器里调用另外一个生成器

```python
yield form语句
当你在一个生成器里需要“嵌套调用”另一个生成器时，用普通的 for 写法很繁琐：
def gen_outer():
    yield 1
    for x in gen_inner():  # 手动遍历子生成器
        yield x
    yield 5

def gen_inner():
    yield 2
    yield 3
    yield 4

print(list(gen_outer()))
# 输出: [1, 2, 3, 4, 5]


简化写法：yield from
yield from <iterable> 等价于：
	•迭代子生成器（或任意可迭代对象）
	•自动转发 send()、throw()、close() 调用
	•自动返回子生成器的返回值（Python 3.3+）
def gen_outer():
    yield 1
    yield from gen_inner()  # 自动迭代 gen_inner()
    yield 5

def gen_inner():
    yield 2
    yield 3
    yield 4

print(list(gen_outer()))
# 输出: [1, 2, 3, 4, 5]

yield from 会捕获子生成器 return 的返回值（这里是 'done'）；
生成器之间的调用链被简化，不再需要手动循环。

```

#### send() —— 向生成器发送数据

生成器不仅可以 yield 数据出去，还可以通过 .send(value) 接收外部传入的数据。
def greeter():
    name = yield "What's your name?"
    yield f"Hello, {name}!"

g = greeter()
print(next(g))          # 启动生成器，运行到第一个 yield
print(g.send("Peter"))  # 向生成器发送值 “Peter”

第一次 next() 启动生成器；
yield 暂停并返回 "What's your name?"；
g.send("Peter") 发送值进入生成器，被赋给变量 name；
程序继续执行下一行，产出 "Hello, Peter!"。

### 7.异常处理

try: 异常捕获
except: 异常处理
else: try里面没有异常的时候才会执行
finally: 不管是否出现异常都会执行
raise：主动抛出异常

异常的体系结构：
BaseException是所有异常的父类
	  |- SystemExit
	  |- KeyboardInterrupt
      |- ......
      |- Exception常规或者说用户使用的所有异常的父类
             |- 
自定义异常：原则上来说继承任何一个异常类即可，通常这个父类应该Exception。
class MyException(Exception):
    ...
为什么要自定义异常？因为系统中自带的异常种类不够丰富，不能满足项目实际需求。

assert: 断言
断言一般用在程序调试中，正常代码中很少出现
例子：
assert 1>2
一旦断言条件为False，就会出现AssertError这个异常

### 8.文件

变量= open（"文件名"，"模式"）

w:只能对文件写，如果文件不存在，则建立新文件；如果文件存在！！则内容全部覆盖

r：只能对文件读，如果文件不存在，那么open的时候就会直接报错

a：a是append表示追加（不能读），如果不存在则建立新文件；如果文件存在，它就在文件结尾进行追加

w，r，和a还可以被写成wt，rt和at，他们的含义完全相同

r+：读写，既能读也可以写，但是要求文件必须存在否则报错，r+实际上还荣有追加的特点。

seek（）跳到文件的第几个字节处

close（）

### 9.with 上下文管理器

上下文管理器

with open（"hello.txt"）as f:

​	...

等价于

f=open （"hello.txt"）

​	...

f.close()

with 后面的对象必须提供 _enter _和______exit__两个魔术方法

```python
class Cat():
    def __enter__(self):
        print('进入')
    def __exit__(self, exc_type, exc_val, exc_tb):
        print('结束')

with Cat() as c:
    print('执行')
```

### 10.模块

Python的模块以.py结尾

执行Python的模块，只需要 python  xxx.py

语法1：

import 模块名 #当使用import导入模块的时候，会将整个模块完整的执行一次。

import  fractions

语法2：

from 模块名 import  函数/类等等

from fraction import Fraction

## 面向对象

### 一、类和对象

class Cat:
    type = '猫科'  # 类属性/类变量

    def __init__(self, name):
        self.name = name  # 属性
    
    def __repr__(self):
        return 'repr'
    
    def __str__(self):
        return 'str'
    
    def eat(self):  # 方法，实例方法
        print(f'{self.name}正在吃饭')
        print(Cat.type)  # 实例方法或者方法可以使用属性或者是类变量/调用类方法
    
    @classmethod
    def get_type(cls):  # 类方法只可以访问类变量和调用其它类方法
        return cls.type
    
    @staticmethod
    def f():
        print('这是一个静态方法，实际上和类没什么关系')
        # 我们用静态方法无非是为了满足面向对象的要求，给它找个类放进去而已

每个对象所共有的，不变的应该是类属性

每个对象都可能不一样的就是属性

如果需要操纵类属性就提供类方法

操纵属性就提供方法

c = Cat('Tom')
print(c)  #优先掉用str   没找到str 调用 repr
print(repr(c))
print(str(c))

#### 调用

对象.属性/方法

```python
class Person:
    def __init__(self, age):
        self.age = age  # 实例属性
    def run(self):  # 实例方法
        print(f"{self.age}岁的人在跑步")

p = Person(20)  # 创建对象
print(p.age)    # 用对象调用实例属性
p.run()         # 用对象调用实例方法
```

建议：类方法/属性，静态方法都用类名进行调用是比较合理的

```python
class Person:
    species = "人类"  # 类属性
    
    @classmethod
    def get_species(cls):  # 类方法
        return cls.species
    
    @staticmethod
    def is_adult(age):  # 静态方法
        return age >= 18

# 用类名调用，更合理
print(Person.species)        # 类属性
print(Person.get_species())  # 类方法
print(Person.is_adult(20))   # 静态方法
```



### 二、访问权限

Python中其实没什么权限，它实际上是不太建议或者主张限制权限的。

1. 公有——默认

2. 私有——只能这个类里面自己用

   一个属性或者方法如果要变成私有，只需要双下划线开头

3. 受保护protected——只有父子关系才能使用

​	父类的内容如果只想让子类使用，用单下划线开头

```python

class Cat:
    def __init__(self, name, color):
        self.__name = name
        self._color = color
    def __f(self):
        pass
    def _g(self):
        print('父类g')

class OrangeCat(Cat):
    """我们演示的_开头的内容表示子类里面可以使用父类内容"""
    def print(self):
        self._color = "orange"  # 子类可以使用父类的_开头内容
    def h(self):
        print('子类h')
        super()._g()

if __name__ == '__main__':
    c = OrangeCat('Tom', '')
    c._g() # 这里实际上违反了受保护的使用规则
    # 我们这里使用子类对象调用受保护，原则上是不允许的
    # 这里之所以出结果，是因为Python实际上并不严格限制权限

    c1 = Cat('Jerry', '')
    # print(c1.__name) 错误的，Python对于私有的监管稍微强了一点，但也不是没有解决办法
    print(c1._Cat__name) # 办法用“名字改写”  _类名__私有内容
```

### 三、继承

单根继承，所有的类的最后总父类都是object

Python支持多重继承，即一个类可以有多个父类（C++允许，java不允许）

==MRO顺序==：当一个类从多个父类继承的时候，同名方法是按照继承顺序从左到右依次查找的

#### super（）调用

使用super（）可以正确调用MRO中下一个类的方法，确保所有父类都能执行到（尤其是在菱形继承中）

#### 菱形继承问题

​    A
   / \
  B   C
   \ /
​    D
class A:
​    def show(self):
​        print("A.show")

class B(A):
    def show(self):
        print("B.show") # 这句话打印完毕后，并没有像预期的调用A的show，而是去执行了C的show
        super().show()  # 菱形继承

class C(A):
    def show(self):
        print("C.show")
        super().show()

class D(B, C):  # 菱形结构
    def show(self):
        print("D.show")
        super().show()  # 遵循MRO顺序，即先调用B中的show

d = D()
d.show()

#### 五、方法重写和方法重载

Python没有直接重载的方法，但是好像默认天生就支持重载

def f(i):
	pass
f(1)
f('hello')  

方法重写是指在继承中的，如果你在一个类里是不可能有方法重写的——可以写但是最后一个生效（但这不是重写）
class A:
    def f(self):
        print('方法f的第一次书写')

def f(self):
    print('方法f的第二次书写')  # ⚠️不是重写/覆盖        

A().f()

下面才是真正的重写
class A:
    def f(self):
        print('方法f在A中')

class B(A):
    def f(self):
        print('方法f在B中')  # 重写/覆盖
A().f()
B().f()

### 四、多态和抽象类

现实世界中的一些抽象概念本来就应该用抽象类来表示。

抽象类唯一的使用方式就是被继承，然后产生出其他抽象类或者类

抽象类无法创建出对象

```python
import math
from abc import ABC, abstractmethod

class Shape(ABC):
    @abstractmethod  # 抽象方法是个契约，强迫自类必须遵循（实现它）
    def area(self):
        ...
    
class Circle(Shape):
    def __init__(self, r):
        self.r = r
        
    def area(self):
        return math.pi * self.r**2d
```

#### 多态和鸭子类型

Python虽然提供了抽象类这个好用的工具，但实际上Python也并不强迫我们使用抽象类。

现实开发过程中，很多人不使用抽象方法来达成这种契约（不强迫），而是默认的认为子类经提供某个方法

==当每一个子类都有属于自己的方法实现时，它就都会使用自己的方法，我们将其称为多态==。

**同一行为在不同对象上有不同表现形式**

class Animal: 
    def speak(self) -> str:
        pass

class Dog(Animal):
    def speak(self) -> str:
        return "Woof!"

class Cat(Animal):
    def speak(self) -> str:
        return "Meow!"

def animal_speak(animal): 
    print(animal.speak())  # 我认为它传进来的对象一定有speak-鸭子类型

animal_speak(dog)

### 六、装饰器  @xxx

1.系统自带的装饰器

```python
class Cat:
    def __init__(self, name, age):
        self.__name = name
        self.__age = age

    @property # 这个装饰器就是让你像用公有属性一样用这个方法     
    def name(self):
        return self.__name

    @name.setter  # 语法:  xxxx.setter
    def name(self, name):
        self.__name = name

    @property  #只能读
    def age(self):
        return self.__age

    @age.setter  #可以改
    def age(self, age):
        if age < 0:
            self.__age = 0
        else:
            self.__age = age

if __name__ == '__main__':
    cat = Cat('Tom', 10)
    print(cat.name)
    cat.name = 'Jerry'
    print(cat.name)

    cat.age = 2
    print(cat.age)
```

自定义装饰器

1.函数版本

2.类版本

装饰器一般来说可以用来增强现有代码的功能

```python
1. 函数版本
def abc(func):  # 参数代表我们修饰的那个函数
    def wrapper(*args, **kwargs):
        print("Before function call")
        result = func(*args, **kwargs)  # 执行原函数，result存放的就是装饰那个函数的结果
        print("After function call")
        return result
    return wrapper # 这里意味着我将被修饰的函数做了增强后将其返回

@abc
def say_hi():
    print("Hi!")
    return 1

say_hi()

2. 类版本
class abc:
    def __init__(self, func):  # 类写装饰器至少在init中包含一个参数
        self.func = func

    def __call__(self, *args, **kwargs):  # 类写装饰器要注意覆盖__call__这个魔术方法
        print("Before function call")
        result = self.func(*args, **kwargs)  # 执行原函数
        print("After function call")
        return result

@abc
def say_hi():
    print("Hi!")

say_hi()
```

### 七、动态添加属性

```python
def ff():
    print('f')
    return 1

class Cat:
    def __init__(self):
        self.z = 'zz'


c1 = Cat()
c1.name = 'Tom'  # 动态添加属性
c1.f = ff  # 动态添加方法

print(c1.name)
c1.f()
# 动态添加的做法只是添加到了对象c1的上面，对类和其它对象没有影响
# 这种做法看起来方便，但是不好。大型项目中不要用，因为会造成对象的不一致

c2 = Cat()
# print(c2.name)  # ❌报错

print(getattr(c1, 'z'))
delattr(c1, 'z')
# print(getattr(c1, 'z'))

# fun = def f():
#     pass

def f():
    pass
fun = f

cc = Cat
```



```python
class AttributeDisplay:
    def getAttributes(self):
        attrs = []
        for key in self.__dict__:
            attrs.append(f'{key}={getattr(self, key)}')
        return ', '.join(attrs)

    def __str__(self):
        return f'[{self.__class__.__name__}: {self.getAttributes()}]'


if __name__ == '__main__':
    class FatherClass(AttributeDisplay):
        count = 0   # 这里的count是没有self做前缀的，所以它属于类而不属于对象，即每一个对象都可以修改这个属性

        def __init__(self):
            self.attr1 = FatherClass.count + 1
            self.attr2 = FatherClass.count
            FatherClass.count += 1


    class ChildClass(FatherClass):
        pass


    f = FatherClass()
    f.f = 1  #动态添加属性 上面的ATTributeDisplay类的 __dict__ 可以捕获到  这个属性只在这一个实例对象有用
    c = ChildClass()
    c.c = 2 #动态添加属性  
    print(f)
    print(c)

# python中的所有的属性都是放在__dict__这个变量中进行保存的
# 每一个对象都会维护自己的__dict__属性
# 假设一个对象的属性非常多怎么办？
# 我们严格限制所有对象都一样——不许动态添加


class Point:
    __slots__ = ('x', 'y')  # 限定只能有 x 和 y 属性
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y

p = Point(1, 2)
# p.z = 134  #这里因为上面已经限制了只有两个属性，所以导致这个不可以动态添加
```

### 八、日期时间

```python
一、日期时间
Python里关于日期和时间的标准库非常丰富，核心主要有：
• time：底层，偏向UNIX时间戳、秒级处理
• datetime：高级，日期和时间运算（常用）
• calendar：日历工具
• zoneinfo（3.9+）：时区处理
• dateutil（第三方库，常配合使用）

1. time模块（底层，偏向时间戳）
主要操作时间戳（1970-01-01 以来的秒数）。

import time
# 当前时间戳
print(time.time())

# 转换为本地时间（struct_time）
print(time.localtime())  
# time.struct_time(tm_year=2025, tm_mon=9, tm_mday=8, ...)

# 格式化输出
print(time.strftime("%Y年%m月%d日 %H:%M:%S", time.localtime()))  # 2025-09-08 17:10:30

# 字符串转时间戳
t = time.strptime("2025年09月08日 12:30:00", "%Y年%m月%d日 %H:%M:%S")  # str变成localtime
print(time.mktime(t))  # mktime是将localtime变成时间戳



2. datetime模块（高级，日期时间处理）
更常用，支持日期/时间/运算。

from datetime import datetime, date, time, timedelta

# 当前时间
now = datetime.now()
print(now)  # 2025-09-08 17:11:00.123456

# 构造时间
d = datetime(2025, 9, 8, 12, 30)
print(d)  # 2025-09-08 12:30:00

# 日期运算
tomorrow = now + timedelta(days=1)
print(tomorrow)

# 日期和字符串转换
s = now.strftime("%Y年%m月%d日 %H:%M:%S")
print(s)

parsed = datetime.strptime("2025年09月08日 12:30:00", "%Y年%m月%d日 %H:%M:%S")
print(parsed)


3. calendar模块（处理日历）
import calendar
# 某个月的日历（字符串形式）
print(calendar.month(2025, 9))

# 判断闰年
print(calendar.isleap(2024))  # True
print(calendar.isleap(2025))  # False

# 一年有多少个闰年
print(calendar.leapdays(2000, 2025))  # 6


4. zoneinfo（Python 3.9+，时区处理）
from datetime import datetime
from zoneinfo import ZoneInfo

dt = datetime.now(ZoneInfo("Asia/Shanghai"))
print("北京时间:", dt)

utc = datetime.now(ZoneInfo("UTC"))
print("UTC 时间:", utc)


5. 实用技巧
5.1 时间戳和datetime的互相转换
import datetime, time
ts = time.time()
dt = datetime.datetime.fromtimestamp(ts)  # 时间戳转成datetime
print(dt)
print(int(dt.timestamp()))  # datetime转成时间戳


5.2 比较日期差
d1 = datetime.date(2025, 9, 1)
d2 = datetime.date(2025, 9, 8)
print(d2 - d1)   # 7 days, 0:00:00


‼️以上关于日期和时间需要掌握的有：
1. time.time()获取时间戳
2. datetime中的所有内容
3. 时间戳和datetime互相转换
```

### 九、多线程

#### 1.多线程的简单例子

from threading import Thread

def worker(name):  # 任务，线程具体要做的事情
    for i in range(1, 61):
        print(f"线程{name}正在循环第{i}次.")

创建两个线程。target参数表示线程要执行的目标函数，args表示传递给worker的参数

t1 = Thread(target=worker, args=('A',))  # 线程对象
t2 = Thread(target=worker, args=('B',))

创建线程后并不代表线程执行了

启动线程，t1和t2一旦启动都会同时执行

多线程和以往程序都不一样，他们打破了既有程序的执行流程（顺序执行）

t1.start()
t2.start()

主线程会继续执行自己的代码

print('zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz')

t1.join() # join表示让主线程一定等待t1执行完毕
t2.join() # join表示让主线程一定等待t2执行完毕

print('uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu')

#### 2.通过继承创建线程

```python

from threading import Thread

class MyThread(Thread):  # 用类表达多线程必须从Thread进行派生
    def __init__(self, name):
        super().__init__()  # 此处必须调用父类的init方法
        self.name = name  # 此处的name是因为后面要用，不是所有多线程的必须内容

    def run(self):  # 鸭子类型，不做强迫但是要有
        # run中放的是这个线程具体要做的事情
        for i in range(1, 61):
            print(f"线程{self.name}正在循环第{i}次.")

t1 = MyThread('A')
t2 = MyThread('B')

t1.start()  # 线程启动的时候实际上会自动寻找run方法
t2.start()
print('zzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzzz')
t1.join()
t2.join()
print('uuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuuu')

```

==当你通过 Thread(target=函数) 创建线程时，run() 会调用你指定的 target 函数。但如果是继承 Thread 自定义类，且没有指定 target，则必须重写 run() 方法 —— 否则父类的 run() 什么都不做，线程启动后会直接结束==

##### lock = Lock() 

```python
import time
from threading import Thread, Lock

counter = 0
lock = Lock()  # 创建一个锁对象，此处还没锁
def safe_increment():
    global counter
    for _ in range(10):
        with lock:  # 真正锁上，
            _counter = counter + 1
            time.sleep(0.5)
            counter = _counter
            # 此处有一个隐含的解锁，上下文管理器with会自动进行解锁操作

t1 = Thread(target=safe_increment)
t2 = Thread(target=safe_increment)

t1.start()
t2.start()
t1.join()
t2.join()

print("最终结果:", counter)
```

==锁的作用是避免多线程对共享变量的 “并发修改冲突”，保证操作的完整性==

```python
import time
from threading import Condition, Thread
from random import uniform, randint

class Buffer:
    def __init__(self, cap = 1): # cap表示list容量 是最大上限 不能变
        self.buffer = []  # 此处就是缓冲区
        self.cap = cap  # 生产者生产的时候1个元素就算满
        self.condition = Condition()

    def put(self, value):
        with self.condition:
            while len(self.buffer) >= self.cap:
                print('⚠️缓冲区已满，停止生产')
                self.condition.wait()
            self.buffer.append(value)
            self.condition.notify()

    def get(self):
        with self.condition:
            while len(self.buffer) <= 0:
                print(f'⚠️缓冲区已空，停止消费')
                self.condition.wait()
            _ = self.buffer.pop(0)
            self.condition.notify()
            return _
```

```python
class Producer(Thread): # 生产者线程，每次生产一个随机数即可
    def __init__(self, buffer):
        super().__init__()
        self.buffer = buffer

    def run(self):
        while True:
            _amount = randint(1, 10)
            self.buffer.put(_amount)
            print(f'生产了{_amount}。', flush=True)

class Consumer(Thread): # 消费者线程，消费就是取出这个随机数即可
    def __init__(self, buffer):
        super().__init__()
        self.buffer = buffer

    def run(self):
        while True:
            print(f'消费了{self.buffer.get()}。', flush=True)


if __name__ == '__main__':
    b = Buffer()
    producer = Producer(b)
    consumer = Consumer(b)
    producer.start()
    consumer.start()
    producer.join()
    consumer.join()

```

```python
import time
from threading import Condition, Thread
from random import randint

class Account: # 注意这个Account不是线程，不继承
    def __init__(self):
        self.balance = 0   # 余额是0
        self.cond = Condition()

    def deposit(self, amount):  # 存钱方法
        with self.cond:
            self.balance += amount
            self.cond.notify() # 因为此处有notify才必须with self.cond

    def withdraw(self, amount):  # 取钱方法
        with self.cond:
            while self.balance < amount:
                print(f'\t⚠️打算取{amount}元，但是不够，余额是{self.balance}。', flush=True)
                self.cond.wait() # 因为此处有wait才必须with self.cond
            self.balance -= amount


class DepositTask(Thread):   # 存钱线程
    def __init__(self, account: Account):
        super().__init__()
        self.account = account

    def run(self):
        while True:
            _amount = randint(1, 10)  # 产生1-10之间的随机数，包含10
            self.account.deposit(_amount)
            print(f'存了{_amount}元，账户余额是{self.account.balance}。', flush=True)
            time.sleep(1)


class WithdrawTask(Thread):  # 取钱线程
    def __init__(self, account: Account):
        super().__init__()
        self.account = account

    def run(self):
        while True:
            amount = randint(1, 10)
            self.account.withdraw(amount)
            print(f'\t取了{amount}元，账户余额是{self.account.balance}。', flush=True)
            time.sleep(0.8)


if __name__ == '__main__':
    a = Account()
    d = DepositTask(a)
    w = WithdrawTask(a)
    d.start()
    w.start()
    d.join()
    w.join()

```

```python
例子3: 两个线程交替打印数字和字母
from threading import Thread, Condition

cond = Condition()  # 此处一定有锁，或者说Condition内部包含锁
turn = None  # 官网管这种变量叫做“谓词”，用来判断现在到达哪个线程了

class PrintNum(Thread):
    def __init__(self, num):
        super().__init__()
        self.num = num

    def run(self):
        global turn
        for i in range(1, self.num + 1):
            with cond:
                if turn is None:
                    turn = 'num' 
                while turn != 'num':  # 此处放while循环主要是为了避免虚假唤醒：被唤醒但是不该轮到自己执行
                    cond.wait()  # 所以还需要它继续阻塞
                print(i, end=' ', flush=True)
                turn = 'char'
                cond.notify() # 释放另一个因为这个cond阻塞的线程


class PrintChar(Thread):
    def __init__(self, c, count):
        super().__init__()
        self.c = c
        self.count = count

    def run(self):
        global turn
        for i in range(self.count):
            with cond:
                if turn is None:
                    turn = 'char'
                while turn != 'char':
                    cond.wait()
                print(self.c, end=' ', flush=True)
                turn = 'num'
                cond.notify()  

ta = PrintNum(5)
tn = PrintChar('A', 5)

ta.start()
tn.start()

ta.join()
tn.join()

——————————————————————————————————
以上代码改写成完全的面向对象代码，去掉全局变量
from threading import Thread, Condition

class Common:
    def __init__(self, num, c):
        self.num = num
        self.c = c
        self.cond = Condition() # 此处一定有锁，或者说Condition内部包含锁
        self.turn = None # 官网管这种变量叫做“谓词”，用来判断现在到达哪个线程了

    def printNum(self):
        for i in range(1, self.num + 1):
            with self.cond:
                if self.turn is None:
                    self.turn = 'num'
                while self.turn != 'num':  # 此处放while循环主要是为了避免虚假唤醒：被唤醒但是不该轮到自己执行
                    self.cond.wait()  # 所以还需要它继续阻塞
                print(i, end=' ', flush=True)
                self.turn = 'char'
                self.cond.notify()  # 释放另一个因为这个cond阻塞的线程

    def printChar(self):
        for i in range(self.num):
            with self.cond:
                if self.turn is None:
                    self.turn = 'char'
                while self.turn != 'char':
                    self.cond.wait()
                print(self.c, end=' ', flush=True)
                self.turn = 'num'
                self.cond.notify()

class PrintNum(Thread):
    def __init__(self, common):
        super().__init__()
        self.common = common

    def run(self):
        self.common.printNum()


class PrintChar(Thread):
    def __init__(self, common):
        super().__init__()
        self.common = common

    def run(self):
        self.common.printChar()

if __name__ == '__main__':
    c = Common(5, 'A')
    ta = PrintNum(c)
    tn = PrintChar(c)

    ta.start()
    tn.start()

    ta.join()
    tn.join()
```

```python
例子4: 使用Event完成交替打印
Event是带一个内部布尔标志的同步原语，初始值为未触发——False
我们可以把上面例子的cond和turn包起来想象成Event
之后有3个常见方法：
• set()：把标志置True，所有在wait()上阻塞的线程会被唤醒；之后新的wait()也会直接通过。
• clear()：把标志置False，新的wait()会阻塞。
• wait()：若当前是True则继续执行后续（即wait无效）；否则阻塞直到别的线程set()

import threading
import tim

a_turn = threading.Event()
n_turn = threading.Event()

def print_A():
    for _ in range(5):
        a_turn.wait()          # 等待轮到字母
        print('A', end=' ', flush=True)
        a_turn.clear()         # 本轮结束，清掉自己的事件
        n_turn.set()           # 轮到数字

def print_num():
    for i in range(1, 6):
        n_turn.wait()          # 等待轮到数字
        print(i, end=' ', flush=True)
        n_turn.clear()         # 本轮结束
        a_turn.set()           # 轮到字母


# 让字母先开始；如果想数字先开始，把下一行改成 n_turn.set()
a_turn.set()

ta = threading.Thread(target=print_A)
tn = threading.Thread(target=print_num)
ta.start(); tn.start()
ta.join(); tn.join()
print()  


Condition是一种围绕共享状态的同步机制。它通常和一个锁、一个条件标志配合使用。线程在调用wait() 时会释放锁并阻塞，直到别的线程在修改了共享状态后调用notify()或notify_all()才会被唤醒。被唤醒的线程通常还需要检查条件是否真的满足，因为可能存在虚假唤醒。所以在使用Condition时，常见的写法是用一个while循环反复检查条件是否满足。这种模式非常适合生产者和消费者的场景，比如“缓冲区非空才能消费”，“缓冲区未满才能生产”。换句话说，Condition的重点是等待一个复杂的逻辑状态变化，线程之间通过条件变量来协调。

Event内部只有一个布尔标志，初始是未触发的。一个线程可以调用wait()阻塞，直到另一个线程调用set()把事件标志置为真，此时所有等待的线程都会同时被唤醒。如果之后要重新使用这个事件，只需调用clear()把标志复位。Event更像一个“一次性信号”或“开关”，不需要显式的锁，也不需要while检查。它的使用场景一般是某个线程完成了准备工作，然后告诉其他线程“可以开始了”；或者多个线程需要等到某个时刻才能一起运行。

总结一下：
Condition是为了解决复杂条件下的线程协作，强调对共享状态的控制和检查；更通用，但写起来稍微复杂
Event是一种单纯的信号机制，用来让线程等待某个明确的时机或通知；轻量，适合简单场景。

例子5: 
import threading

# 两个信号量：谁的值>0，谁就能先干活
semA = threading.Semaphore(1)  # A 先打印，相当于 V 一次
semN = threading.Semaphore(0)  # 数字先阻塞

def print_A():
    for _ in range(5):
        semA.acquire()                  # P：等待轮到字母
        print("A", end="", flush=True)  # 打印
        semN.release()                  # V：放行数字

def print_num():
    for i in range(1, 6):
        semN.acquire()                  # P：等待轮到数字
        print(i, end="", flush=True)    # 打印
        semA.release()                  # V：放行字母

if __name__ == "__main__":
    tA = threading.Thread(target=print_A)
    tN = threading.Thread(target=print_num)
    tA.start(); tN.start()
    tA.join();  tN.join()
    print()  # 换行


```

### 十、异步编程

```

异步（Asynchronous）：比如一个任务等待，可以暂时“挂起”，切换去执行别的任务，不会傻等。
适合大量I/O操作（比如网络爬虫、数据库请求）。

Python的异步主要用asyncio库，基于事件循环event loop
import asyncio

async def task(name):
    print(f"{name} 开始")
    await asyncio.sleep(5)   # 模拟耗时I/O
    print(f"{name} 完成")

async def main():
    # 并发执行
    await asyncio.gather(
        task("任务1"),
        task("任务2"),
    )
asyncio.run(main())
```

十一、IO流

```python

1. 核心概念
Python把I/O统一为类文件对象 (file-like object)，主要分为几类：
• 文本流 (Text I/O) → 读写字符串 (str)
• 二进制流 (Binary I/O) → 读写字节 (bytes)

• 缓冲流 (Buffered I/O) → 提升读写性能
• 原始流 (Raw I/O) → 底层、未缓冲
这些都在io模块里实现，open()默认就是用这些类构造的。

2. 文本流 —— 对应open
读写对象：str（Unicode 字符串）
实现类：io.TextIOWrapper
特点：会做编码/解码（str ↔ bytes），通常默认 UTF-8

with open("hello.txt", "w", encoding="utf-8") as f:
    f.write("你好，Python\n")   # 写入 str

with open("hello.txt", "r", encoding="utf-8") as f:
    content = f.read()         # 读出 str
    print(type(content), content)  


3. 二进制流
读写对象：bytes（原始二进制数据）
实现类：io.BufferedReader、io.BufferedWriter 或 io.BufferedRandom，取决于是读还是写
特点：不会做编码转换，适合处理图片、音频、网络数据
# 写入二进制
with open("data.bin", "wb") as f:
    f.write(b"\x48\x65\x6C\x6C\x6F")   # 写入 Hello 的 ASCII

# 读取二进制
with open("data.bin", "rb") as f:
    data = f.read()
    print(type(data), data)


4. 缓冲流
实现类：io.BufferedReader、io.BufferedWriter、io.BufferedRandom
实际上，open() 在 "b" 模式下会返回缓冲流对象。
import io, os

# 打开底层文件描述符 (原始文件句柄)
fd = os.open("buffered.txt", os.O_RDWR | os.O_CREAT)

# 用 FileIO 包装 (Raw I/O)
raw = io.FileIO(fd, "w+")

# 再用 BufferedWriter 包装
buf = io.BufferedWriter(raw)

buf.write(b"Buffered I/O Example\n")
buf.flush()   # 强制写出，否则可能留在缓冲区

buf.close()


5. 原始raw
作用：直接操作操作系统底层文件描述符（不缓冲）
实现类：io.FileIO
特点：性能低，但控制最精确，通常被缓冲流包装

为了使用原始流，需要直接使用FileIO类，相对繁琐
import io
with io.FileIO("raw.txt", "w") as f:
    f.write(b"Raw I/O write\n")   # 必须是 bytes


6. open()的分层机制
我们之前使用过的open()返回的对象是多层包装的，比如：
open("file.txt", "r") → TextIOWrapper(BufferedReader(FileIO))
open("file.bin", "rb") → BufferedReader(FileIO)

下面是一个IO流的分层示意图：

Text I/O:     TextIOWrapper       utf人可以识别
                    ↑
Buffered I/O: BufferedReader / BufferedWriter   带缓冲
                    ↑
Raw I/O:         FileIO  每次读/写一个字节

```

```python

业务：具体要做的事情

技术：你为了完成某个业务所需要技能点

技术学会了，只需要用到不同的业务上就可以了。


大模型——ChatGPT

需要大模型控制其它内容——MCP


在线大模型 —— ChatGPT的API、国产
Python写程序调用

本地大模型
	—— LM Studio 图形界面，好用
	—— Ollama 命令行，专业开发用
以上两个都是工具，用于下载大模型到本地
但是本地大模型除非电脑配置非常好，一般都有点弱智。


import requests
def get_completion(prompt, model="llama3.2:latest", temperature=0):
    url = f"http://localhost:11434/api/chat"
    payload = {
        "model": model,
        "messages": [{"role": "user", "content": prompt}],
        "options": {"temperature": temperature},
        "stream": False
    }
    resp = requests.post(url, json=payload, timeout=120)
    resp.raise_for_status()
    data = resp.json()
    # Ollama /api/chat 的返回结构：{"message": {"role":"assistant","content":"..."} , ...}
    return data["message"]["content"]


print(get_completion('你是谁，你的版本是什么'))



from openai import OpenAI
client = OpenAI()
def get_completion(prompt, model="gpt-4o-mini", temperature=0):
	response = client.responses.create(
	    model= model,
	    input= prompt,
	    temperature=temperature
	)
	return response.output_text

print(get_completion('你是谁,你的版本是什么'))
```

# 大模型

目录

1.大模型的基本概念

2.自动补全视角的LLM

3.大模型的标准概念

4.大模型的关键指标

5.大模型的分类

6.常见模型

7.大模型的部署与推理工具

## 1.大模型的基本概念

1.大模型是什么？

我们经常说的大模型即 Large Language Model ，LLM。

这个大主要体现在三个反方面：大参数量 + 大数据 +大算力

==大参数量==

大模型里面有很多很多“旋钮 ”，这些旋钮的组合决定它怎么理解语言，怎么生成内容。

这些“旋钮”就是参数。现在主流模型都在几十亿，上前亿

==大数据==

它在海量的文本数据上训练：
		网页、书籍、论文
		对话、代码
		各种公开语料	

==大算力==

训练这样一个模型，需要大量GPU，TPU集群，跑几周到几个月。

## 2.自动补全视角的LLM

我们用一个简单的视角来看：

可以把大模型理解为一个超级强大的“自动补全引擎”。

大家平时大字的时候，手机输入法会给你联想词

比如你打：“我今天心情”，他会联想“很好”“不好”之类的。

LLM 做的事情，本质上就是：
给定前面的所有文字，预测下一个最合适的token是什么？
然后：
	•	预测出一个token，就把它接在后面
	•	接着再预测下一个
	•	不断重复，就变成了一段完整的话、一篇文章、一段代码


“今天天气很好，我想去公园，然后”
模型就会去预测后面一句最可能的继续内容是什么。

==它特别厉害的地方在于==：
	•	它不是只看前面几个字，而是可以看很长的上下文；
	•	而且不是死记具体句子，而是在大量文本中学会了整体的统计模式。
所以它不是数据库，不是查表。
它更像是一个训练了很久的「语言模式机器」。

## 3.大模型的标准概念

大模型：超大参数数量的深度神经网络（以Tranformer为主），通过大规模数据预训练得到通用表征（能力），在经指令微调让它按照人的要求办事。

## 4.大模型的关键指标

​            参数量：大模型里每一个参数是一个可训练的float，比如float16或者float32。B=10**9,常见的3B，7B，70B等等。数值越大通常能力越强，算力/内存越贵

​	   

​	以 float16 为例：
​	7B模型：7 × 10⁹个参数
​	每个参数2字节
​	大约需要14 GB 显存/内存存模型

​        上下文长度：一次可看的Token数（如8k，128k）

​	训练阶段：预训练--->监督微调（SFT）--->偏好对齐（RLHF）--->(可选)RAG在推理时拼接外部知识

​	量化Quantization：把FP16/FP32权重量化到int4/8以换取更低内内存与更快推理

​	蒸馏Knowledge Distillation 用来把一个大而强的模型压缩成一个更小，更轻，更快的模型，但尽量保持接近的能力。

​	蒸馏是训练了一个更小的模型，让它学会大模型的能力-----本质是“训练”。

​	量化是把模型的参数从浮点数压缩到更低精度如INT4-----本质是“压缩”

## 5.大模型的分类

### 5.1 按架构

Decoder-only（自回归）：GPT、Llama、Mistral等，最适合对话/写作/代码。
Encoder-only（掩码理解）：BERT、RoBERTa等，最适合分类、检索、嵌入常用。
Encoder–Decoder（Seq2Seq）：T5/FLAN-T5、mT5等，最适合翻译、摘要等序列到序列任务。

### 5.2 按训练目标

Causal LM（下一词预测）：GPT/Llama路线
Masked LM（掩码恢复）：BERT路
Seq2Seq：输入/输出成对建模：T5
扩散/生成：图像/音频（Stable Diffusion、AudioLM等）

### 5.3. 按模态

纯文本：LLM
视觉：图像/视频理解与生成（ViT、SAM、Stable Diffusion）
语音：ASR（语音转文字）、TTS（文字转语音）
多模态：文本+图像/音频（VLM，如 GPT-4o、LLaVA、Llama 3.2 Vision）

### 5.4 按用途和能力层级分类

​	•	基础模型 Base Model：只在大规模语料上做过预训练，有很强的语言建模能力。但如果你直接跟它说：“请一步一步解释给我听”，它不一定明白你是在提要求，可能会变成“续写小说”那种风格

​	•	指令微调模型 Instruction Model：在大量“指令 → 回答”的数据上再训练
学会了：
人说“请翻译以下内容”，它应该给出翻译
人说“列出 5 点建议”，它应该用列表形式回答
这类训练叫做指令对齐 / 指令微调

3.	工具增强/Agent型系统
在一个指令模型的基础上，再加上各种工具：
知识库检索（RAG）
数据库查询
代码执行环境
第三方 API（比如天气、股票、搜索引擎）
模型的角色变成：负责“理解用户需求 + 决定调用哪些工具 + 把结果组织成自然语言”

### 5.5 按部署形态

云端API
本地推理（CPU/GPU/Apple Silicon）
边缘设备

## 6.常见的模型

通用对话（开源）：Llama 3.1/3.2（3B/8B/70B）、Mistral 7B / Mixtral 8×7B、Phi-3/4-mini(-instruct)。
通用对话（闭源）：GPT-4/4o/4.1，Claude 3.5/3.7，Gemini 1.5 Pro/Flash。
代码：Code Llama、StarCoder2、Mistral Codestral、Phi-4-mini-instruct。
嵌入：nomic-ai/nomic-embed-text-v1.5、bge-small/base-en-v1.5、intfloat/e5-large-v2、OpenAI text-embedding-3-small/large。
重排序：bge-reranker-base/large、Cohere rerank。
语音：Whisper（ASR）、XTTS/Piper/Bark（TTS）。
多模态：GPT-4o（闭源）、LLaVA / Llava-OneVision、Llama 3.2-Vision（开源）。

## 7.大模型的部署与推理工具

• llama.cpp：C++实现的轻量级LLM推理引擎，支持CPU/GPU，配合GGUF使用。最早是为了在CPU上本地跑Meta的LLaMA 模型写的一个小项目
• Ollama：本地大模型管理/运行工具，封装了llama.cpp，支持一行命令下载/运行。
• LM Studio：图形界面客户端，本地运行GGUF模型，提供OpenAI兼容API。
• vLLM：高性能推理引擎，支持GPU并行，常用于服务化部署。
• Text Generation Inference (TGI)：Hugging Face的推理服务器，优化GPU批处理。
• TensorRT-LLM：NVIDIA推出的高性能推理框架，针对GPU。

## 8.大模型的文件格式：

• GGUF：llama.cpp新一代量化文件格式，替代旧的GGML。常用于本地推理（LM Studio、Ollama）。
• Safetensors：Hugging Face推出的安全、高效的模型参数存储格式（替代 pickle/pt）。Hugging Face是一个专门为AI/大模型生态提供模型、数据、工具、推理和社区的平台。是大模型圈的GitHub + 生态基础设施。
• ONNX (Open Neural Network Exchange)：跨框架通用模型格式，可以在PyTorch、TensorFlow、Caffe2、ONNX Runtime 之间互转。
• FP32 / FP16 / BF16 / INT8 / INT4：模型参数精度/量化等级：数字越小，模型越轻便、推理更快，但精度可能下降。

### ONNX（跨框架的标准模型格式）

ONNX（Open Neural Network Exchange）是一种跨框架的标准化模型格式，可实现不同深度学习框架（如  PyTorch、TensorFlow）训练的模型在部署端（如 ONNX  Runtime、TensorRT）的兼容运行。以下通过代码示例展示其核心流程：**模型导出为 ONNX 格式**→**用 ONNX Runtime 加载并推理**。

### 示例 1：PyTorch 模型导出为 ONNX 格式

以简单的 CNN 模型为例，将 PyTorch 模型导出为`.onnx`文件：

python

运行

```python
import torch
import torch.nn as nn

# 定义一个简单的PyTorch模型
class SimpleCNN(nn.Module):
    def __init__(self):
        super().__init__()
        self.conv = nn.Conv2d(3, 16, kernel_size=3, stride=1, padding=1)
        self.relu = nn.ReLU()
        self.fc = nn.Linear(16*32*32, 10)  # 假设输入为32x32的RGB图像

    def forward(self, x):
        x = self.conv(x)
        x = self.relu(x)
        x = x.view(x.size(0), -1)  # 展平
        x = self.fc(x)
        return x

# 实例化模型并设置为推理模式
model = SimpleCNN()
model.eval()

# 构造一个示例输入（批量大小1，3通道，32x32图像）
dummy_input = torch.randn(1, 3, 32, 32)

# 导出为ONNX格式
onnx_path = "simple_cnn.onnx"
torch.onnx.export(
    model,               # 要导出的模型
    dummy_input,         # 示例输入（用于确定输入形状）
    onnx_path,           # 保存路径
    input_names=["input"],  # 输入节点名称
    output_names=["output"],# 输出节点名称
    dynamic_axes={"input": {0: "batch_size"}, "output": {0: "batch_size"}}  # 支持动态批量大小
)

print(f"模型已导出至 {onnx_path}")
```

### 示例 2：用 ONNX Runtime 加载并推理 ONNX 模型

安装依赖：`pip install onnxruntime`（CPU 版）或`pip install onnxruntime-gpu`（GPU 版）

python

运行

```python
import onnxruntime as ort
import numpy as np

# 加载ONNX模型
onnx_path = "simple_cnn.onnx"
session = ort.InferenceSession(onnx_path)  # 创建推理会话

# 获取输入/输出节点名称（需与导出时一致）
input_name = session.get_inputs()[0].name
output_name = session.get_outputs()[0].name

# 构造输入数据（需与导出时的形状匹配，这里用随机数据模拟）
input_data = np.random.randn(1, 3, 32, 32).astype(np.float32)  # ONNX默认用float32

# 执行推理
outputs = session.run([output_name], {input_name: input_data})

# 输出结果（模型对10个类别的预测分数）
print("推理结果形状：", outputs[0].shape)  # 应为 (1, 10)
print("推理结果：", outputs[0])
```

### 示例 3：TensorFlow 模型导出为 ONNX 格式

需安装`tf2onnx`：`pip install tf2onnx`

python

运行

```python
import tensorflow as tf
from tf2onnx import convert

# 定义一个简单的TensorFlow模型
model = tf.keras.Sequential([
    tf.keras.layers.Dense(64, activation='relu', input_shape=(10,)),
    tf.keras.layers.Dense(32, activation='relu'),
    tf.keras.layers.Dense(2, activation='softmax')
])

# 保存TensorFlow模型
tf_model_path = "tf_model"
model.save(tf_model_path)

# 转换为ONNX格式
onnx_path = "tf_model.onnx"
convert.from_keras(model, output_path=onnx_path)

print(f"TensorFlow模型已转换为ONNX格式：{onnx_path}")
```

### 核心逻辑总结

1. **导出**：通过框架自带工具（如`torch.onnx.export`、`tf2onnx`）将模型转为`.onnx`，本质是用标准化结构描述模型的层、参数和计算逻辑。
2. **推理**：用 ONNX Runtime 等工具加载`.onnx`文件，无需依赖原训练框架即可执行推理，实现 “一次导出，多端部署”。

这种跨框架兼容性，让模型能轻松迁移到不同硬件（CPU、GPU、边缘设备），是工业级部署的关键技术。

那末  pytorch和tensotflow 导出的onnx可以混用吗？

PyTorch 和 TensorFlow 导出的 ONNX 模型**可以混用**，核心原因是 ONNX 作为标准化格式，屏蔽了原训练框架的差异，只要模型结构和输入输出格式兼容，就能在同一部署环境中协同工作（如用 ONNX Runtime 同时加载并调用两种框架导出的 ONNX 模型）。

关键前提：兼容性由模型本身决定，与原框架无关

ONNX 的标准化设计确保了 “框架无关性”，混用的核心限制不在于 “是否来自 PyTorch 或 TensorFlow”，而在于：

1. **模型功能与输入输出匹配**

例如，PyTorch 导出的图像分类 ONNX 模型（输入为 3×224×224 的图像）和 TensorFlow 导出的目标检测 ONNX 模型（输入为同尺寸图像），可在同一管道中先后调用（先分类再检测），只要输入图像格式一致即可。

**ONNX 版本与算子兼容性**

1. 不同框架导出的 ONNX 模型可能依赖不同版本的 ONNX 规范（如 ONNX v1.8 vs v1.12），或使用某些框架特有的扩展算子（但主流算子如 Conv2d、ReLU 均被 ONNX 标准支持）。若存在小众算子，可能需要通过 `onnx-simplifier` 简化或补充算子库。

### 示例：混用 PyTorch 和 TensorFlow 导出的 ONNX 模型

假设我们有两个 ONNX 模型：

- `pytorch_model.onnx`：PyTorch 导出的图像预处理模型（如归一化、resize）。
- `tf_model.onnx`：TensorFlow 导出的图像分类模型。

可通过 ONNX Runtime 依次调用，实现 “预处理→分类” 的完整流程：

python

运行

```python
import onnxruntime as ort
import numpy as np

# 加载两个不同框架导出的 ONNX 模型
session_pytorch = ort.InferenceSession("pytorch_model.onnx")
session_tf = ort.InferenceSession("tf_model.onnx")

# 获取输入输出名称
input_pytorch = session_pytorch.get_inputs()[0].name
output_pytorch = session_pytorch.get_outputs()[0].name
input_tf = session_tf.get_inputs()[0].name
output_tf = session_tf.get_outputs()[0].name

# 原始图像数据（假设为 3×256×256）
raw_image = np.random.randn(1, 3, 256, 256).astype(np.float32)

# 1. 用 PyTorch 导出的模型做预处理
preprocessed = session_pytorch.run([output_pytorch], {input_pytorch: raw_image})[0]

# 2. 用 TensorFlow 导出的模型做分类（输入为预处理后的结果）
prediction = session_tf.run([output_tf], {input_tf: preprocessed})[0]

print("最终分类结果：", prediction)
```

### 总结

- **可行性**：PyTorch 和 TensorFlow 导出的 ONNX 模型完全可以混用，ONNX 格式本身消除了框架差异。
- **注意点**：需确保模型间输入输出的形状、数据类型一致，且依赖的 ONNX 算子被部署环境（如 ONNX Runtime）支持。
- **优势**：这种混用能力让开发者可灵活组合不同框架的优势模型（如用 PyTorch 做特征提取，TensorFlow 做下游任务），大幅提升部署灵活性。

## 9.大模型的训练和优化

• LoRA (Low-Rank Adaptation)：微调方法，只训练少量额外参数，大幅减少算力需求。
• QLoRA：在量化模型上做LoRA微调，更省显存。
• SFT (Supervised Fine-Tuning)：监督微调，让模型学会按人类指令响应
• RLHF (Reinforcement Learning with Human Feedback)：结合人类反馈做强化学习，用于对齐人类偏好
• DPO (Direct Preference Optimization)：近年流行的RLHF替代方案，直接优化偏好函数

## 最后总结一下，大模型的生态分为三层：

1. 模型本身（Meta LLaMA、OpenAI GPT、Anthropic Claude…）

2. 推理框架（Inference Engines）：基本都是软件安装模式或者源代码形式编译运行
• llama.cpp → CPU/GPU 通吃，轻量，适合本地。
• vLLM → 专注高吞吐 GPU 推理（特别适合做 API 服务）。
• TGI (Text Generation Inference) → Hugging Face 出品，支持 LLaMA、Mistral 等。
• TensorRT-LLM → NVIDIA 出的，专门优化 GPU 推理。
• DeepSpeed-Inference → 微软出品，GPU 大规模优化。

3. 本地部署工具：都是上面推理框架的封装
• Ollama → 用一句 ollama run llama2 就能在本地跑。
• LM Studio → 桌面 GUI，能下载 GGUF 模型并跑，背后就是 llama.cpp。
• GPT4All → 类似 Ollama，专注本地模型生态。

4. 训练微调框架
• Hugging Face Transformers → 标准库，加载模型、训练、推理。（魔搭社区）
• PEFT / LoRA → 微调工具（轻量化微调）。
• Colossal-AI / DeepSpeed → 大规模分布式训练。
• Megatron-LM → NVIDIA 出的分布式训练框架。

## ==大模型API调用==

ubuntu   ~/.profile
mac:     ~/.zshrc   ~/.zprofile

export DEEPSEEK_API_KEY=xxxxxxx

source ~/.profile
echo $DEEPSEEK_API_KEY


目前为止，不管哪个大模型都不太可能使用自己发明的API来完成操作了。
因为OpanAI进入市场早，地位领先。
程序员在编写代码的时候，早就习惯使用OpenAI的写法和流程，所以其它大模型只能跟随去兼容。
OpenAI历史上做过一次大的变动，即1.0版本的API的产生。

下面这段是DeepSeek的写法

```python
from openai import OpenAI
import os
client = OpenAI(api_key=os.getenv('DEEPSEEK_API_KEY'), base_url="https://api.deepseek.com")

client表示我们指向大模型的一个连接

def get_completion(prompt, model="deepseek-chat", temperature=0):
    response = client.chat.completions.create(
        model=model,
        messages=[{"role": "user", "content": prompt}],  # type: ignore[arg-type]
        temperature=temperature
    )
    return response.choices[0].message.content
print(get_completion('hello'))

下面这段是OpenAI的写法
from openai import OpenAI
client = OpenAI()
def get_completion(prompt, model="gpt-4o-mini", temperature=0):
	response = client.responses.create(
	    model= model,
	    input= prompt,
	    temperature=temperature
	)
	return response.output_text
print(get_completion('hello'))
```

结论
1. 对于API，经常变动比较大，应该时刻保持最新状态
2. 这些API没必要纠结某一个参数，某几个函数到底什么意思，整体能完成功能即可


我们之前写的代码都是调用在线的大模型，但是很多国企，保密单位不允许使用在线大模型。
所以必须本地搭建大模型，比如deepseek r1是很多企业指定的。
ollama有很多命令，不用背，需要的时候让AI生成即可。
ollama有点像Docker

当一个大模型在本地的时候，我们如何对其进行调用？
通过http协议直接访问它就可以了。

1. curl
curl --output tomcat.tar.gz https://dlcdn.apache.org/tomcat/tomcat-11/v11.0.14/bin/apache-tomcat-11.0.14.tar.gz

curl -XPOST http://localhost:11434/api/chat
11434是一个ollama的端口，在ollama里的所有大模型都通过这个端口进行访问。

2. 浏览器
浏览器默认发出的都是GET请求，我们的ollama要求使用POST请求

3. 代码request
   
   ```python
   2. import requests
      def get_completion(prompt, model="llama3.2:latest", temperature=0):
       url = f"http://localhost:11434/api/chat"
       payload = {
           "model": model,
           "messages": [{"role": "user", "content": prompt}],
           "options": {"temperature": temperature},
           "stream": False
       }
       resp = requests.post(url, json=payload, timeout=120)
       resp.raise_for_status()
       data = resp.json()  # 拿到大模型返回的结果
   
      Ollama /api/chat 的返回结构：{"message": {"role":"assistant","content":"..."} , ...}
   
       return data["message"]["content"]
   
   response = get_completion('hello')
   print(response)
   ```
   
   

## 提示词



```
text=f"""
你应当通过提供尽可能清晰和具体的指令，
来表达你希望模型做什么。
这将引导模型朝着期望的输出方向发展，
并减少收到不相关或错误响应的可能性。
不要将写出清晰的提示与写出简短的提示混为一谈。
在许多情况下，
更长的提示能为模型提供更多的清晰度和上下文，
从而可能产生更详细、
更相关的输出
"""
prompt = f"""
将由三个反引号分隔的文本总结成一句话。
<{text}>
"""

#将三个反引号分隔的文本总结成一句话

from completion import get_completion
print(get_completion(prompt))
```

### 提示词2-结构化输出

```python
prompt=f"""
生成三个虚构的书名，附上作者和类型，以 JSON 格式呈现，包含以下键名：book_id、title、author、genre。
"""


from completion import get_completion
print(get_completion(prompt))
```

### 提示词3-要求模型检查是否满足条件

```python
text_1 = f"""泡茶很简单！首先，你需要把水烧开。在烧水的时候，拿一个杯子，放进一个茶包。水烧到足够热后，就把水倒在茶包上。让它静置一会儿，好让茶叶浸泡出味道。几分钟后，把茶包拿出来。如果你喜欢，可以加些糖或牛奶调味。就这样！你就能享用一杯美味的茶了。"""prompt = f"""
你会收到由三引号分隔的文本。如果文本包含一系列指令，请按照以下格式重写这些指令：
步骤 1 - ...
步骤 2 - ……
步骤 N - …
如果文本不包含一系列指令，只需写下 “未提供步骤。”
"""{text_1}"""
"""from completion import get_completion
print(get_completion(prompt))
text_2 = f"""
今天阳光明媚，鸟儿在歌唱。这是个去公园散步的好天气。花儿在绽放，树木在微风中轻轻摇曳。人们在户外活动，享受着这宜人的天气。有些人在野餐，有些人在玩游戏，还有些人只是在草地上放松。这是一个在户外度过时光、欣赏大自然美景的完美日子。"""prompt = f""" 你会收到由三引号分隔的文本。如果文本包含一系列指令，请按照以下格式重写这些指令：步骤 1 - ...步骤 2 - ……
步骤 N - …
如果文本不包含一系列指令，只需写下 “未提供步骤。”
"""{text_2}"""
"""
from completion import get_completion
print(get_completion(prompt))
```

### 提示词4-风格一致性提示词

```
prompt = f"""

请保持一致的风格作答。

<孩子>: 教我什么是耐心吧。

<祖父母>: 能冲刷出最深峡谷的河流，源自涓涓细泉；最恢弘的交响乐，始于单个音符；最繁复的挂毯，起于一根孤线。

<孩子>: 教我什么是坚韧吧。

"""from completion import get_completionprint (get_completion (prompt))
```

