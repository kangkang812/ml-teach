from io import BytesIO
from itertools import groupby
import uvicorn
import matplotlib.pyplot as plt
from fastapi import FastAPI, UploadFile, File, HTTPException
import pandas as pd
from fastapi.responses import StreamingResponse

app = FastAPI()

@app.get("/analyze/salary_by_district")
async def analyze_salary_by_district(file: UploadFile):

    with open(r"..\download\{}".format(file.filename),"wb") as f:
        f.write(file.file.read())
    data=pd.read_csv(r"..\download\{}".format(file.filename))

    required_columns={"district","salary"}
    missing_columns=required_columns - set(data.columns)
    if missing_columns:
        mes = ",".join(missing_columns)
        raise HTTPException(status_code=400,
                            detail=f"csv缺少不要字段：{ mes }")

    salary_stats=data.groupby("district")["salary"].agg(["mean","max","min"])

    #将统计结果写入excel（内存生成）
    excel_buffer=BytesIO()
    with pd.ExcelWriter(excel_buffer,engine="openpyxl") as writer:#写入统计结果表
        salary_stats.to_excel(writer)

    excel_buffer.seek(0)
    return StreamingResponse(excel_buffer,
                             media_type="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet",
                             headers={"Content-Disposition": f"attachment; filename={file.filename}"}) #以附件的形式处理，强制下载

@app.get("analyze/company_count_chart")
async def analyze_company_count_chart(file: UploadFile):
    #判断是不是CSV文件
    if not file.filename.endswith(".csv"):
        raise HTTPException(status_code=400,detail="仅支持CSV文件上传")
    #读取并解析文件
    try :
        df=pd.read_csv(file.file)   #用pandas读取上传文件对象（file.file是文件流）
    except Exception as e :
        raise HTTPException(status_code=400,detail=f"CSV文件解析失败：{str(e)}")

    finally: #无论是否解析成功，都关闭文件流，避免资源泄露
        await file.close()

    #验证CSV是否包含必要字段（district和company）
    required_columns={ "district","salary"}
    missing_columns=required_columns - set(df.columns)
    if missing_columns:
        raise HTTPException(status_code=400,
                            detail=f"CSV缺少必要字段：{','.join(missing_columns)}"
                            )
    #统计各地区的公司数量
    #按照district分组，统计每个分组的company数量（去重，避免同一个公司重复计数）
    company_count=df.groupby("district")["salary"].nunique().reset_index()
    #重命名列方便后续使用
    company_count.columns=["地区","公司数量"]

    #绘图
    plt.figure(figsize=(10,6))
    plt.bar(company_count["地区"],company_count["公司数量"],color="#1f77b4")
    plt.title("各地区公司数量统计",fontsize=24)
    plt.xlabel("地区",fontsize=12)
    plt.ylabel("公司数量",fontsize=12)
    plt.xticks(rotation=45)
    plt.tight_layout()

    #将图表保存到内存字节流（避免生成本地文件）
    img_buffer = BytesIO()
    plt.savefig(img_buffer, format="png",dpi=100) #将图表保存为png格式到字节流
    img_buffer.seek(0) #重置字节流指针到开头，以便后续读取
    plt.close() #关闭绘图对象，释放资源

    #流式返回png文件给前端下载
    return StreamingResponse(img_buffer,media_type="image/png",
                             headers={"Content-Disposition": f"attachment;filename=地区公司统计数量.png"})




