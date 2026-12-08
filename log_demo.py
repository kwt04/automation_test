import logging
# 这是买了一个黑匣子，并设置了它的规则
logging.basicConfig(
    level=logging.INFO,  
    format='%(asctime)s - %(levelname)s - %(message)s', 
    filename='logs/run.log', 
    filemode='a' ,
    encoding='utf-8'
)
# 这是往黑匣子里写内容
logging.info("这是一条普通信息，记录测试开始了")
logging.error("这是一条报错信息，接口挂了！")