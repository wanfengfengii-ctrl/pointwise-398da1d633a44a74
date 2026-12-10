# 双列炉光闸

试片随编号载架进炉。闸首对齐两个工位的标签，探头每微秒采一拍。接线只把一份探头件送入复核台。复核员在闸末领取架号回执，并按各架累计值决定是否继续循环。

`heatgate.instrument.capture(numbers)` 接受本闸实际经过的零至两个不同架号，返回探头线路字节。检测头独立于复核台。首拍在拍图首字节最高位，最后一拍在末字节的位6，位7是倒数第二拍。CRC32与Python标准库zlib.crc32一致。

`heatgate.station.Station()` 建立计数全零的工位。`feed(chunk)` 接收任意分片，`end()` 表示一个外部闸末，交回升序架号列表或字符串 `BAD_GATE`。下一次 `end()` 对应下一闸。`counters.count(number)` 查单架计数，`counters.snapshot()` 按0至63号返回计数元组。`heatgate.furnace.Furnace.pass_gate(numbers, cuts=())` 走实际标签、探头和收件链，cuts是线路字节中的切点。`cycles(number)` 返回该载架已通过的循环数。

从根目录运行 `python3 incident.py` 可逐闸读取事故的线路拍图、回执和四架计数。`python3 -m heatgate.demo` 在一台工位上接收短件，再依次接收两组双架并查账。输出来自实收回执和当前计数。

`python3 -m unittest -v test_gate` 运行原测试。`python3 qualification.py` 由供料进程产生实际探头件，独立复核进程仅从管道收件。供料侧核对拍图和回执，复核侧计入业务模块载入至末闸读数的跟踪分配。`.pointwise-runtime.json` 登记预编译、完整核验和演示入口。`python3 verify.py` 汇总原测试、事故检查和全班负载，任一业务检查失败即返回非零。
