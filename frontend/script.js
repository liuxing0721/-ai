async function sendTask() {
    const prompt = document.getElementById("prompt").value;
    const responseDiv = document.getElementById("response");
    responseDiv.textContent = "处理中...";
    try {
        const res = await fetch("http://localhost:8000/api/task", {
            method: "POST",
            headers: { "Content-Type": "application/json" },
            body: JSON.stringify({ prompt })
        });
        const data = await res.json();
        if (data.error) {
            responseDiv.textContent = "错误: " + data.error;
        } else {
            responseDiv.textContent = `模型: ${data.model}\nToken 消耗: ${data.tokens_used}\n\n结果:\n${data.response}`;
        }
    } catch (err) {
        responseDiv.textContent = "请求失败: " + err;
    }
}