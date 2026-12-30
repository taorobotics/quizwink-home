# 岁笺 · 羊年红包封面

[在线制作](https://quizwink.com/hongbao/)　·　[安装 Skill](https://quizwink.com/hongbao/#skill)　·　[GitHub 源码](https://github.com/taorobotics/hongbao-studio)　·　[Quizwink 开源工具箱](https://quizwink.com/)

三款羊年画稿分别采用朱漆描金、青绿山水和羊毛针毡风格。可用自己的 JPG、PNG 或 WebP 替换画稿，调整留白和取景，预览拆红包、聊天气泡、纯图和贺卡。导出的封面不含模拟控件，贺卡保留祝福语。

网页支持[简体中文](https://quizwink.com/hongbao/)、[繁體中文](https://quizwink.com/hongbao/?lang=zh-Hant)、[English](https://quizwink.com/hongbao/?lang=en) 和[日本語](https://quizwink.com/hongbao/?lang=ja)。离线使用时，下载并解压[完整源码包](hongbao-studio.zip)，双击其中的 `index.html`。

在[动态封面](https://quizwink.com/hongbao/#motion)中，点画面可播放或暂停金光绕角、仙鹤过月和梅花轻落。三款原版 MP4 都是 960 × 1280、24 帧/秒、3 秒静音视频，不套用自选原图和祝福。GIF 仅供预览。完整源码包附有用自选画稿重绘动效的脚本，上传前请核对[微信制作规范](https://cover.weixin.qq.com/cgi-bin/mmcover-bin/readtemplate?t=page/index.html#/doc?page=design)。

<a name="skill"></a>

## 安装 Skill

在[岁笺的 Skill 面板](https://quizwink.com/hongbao/#skill)复制安装指令，或直接将下方提示词发给支持 Agent Skills 的助手。手动安装时，可下载[独立 Skill 压缩包](hongbao-studio-skill.zip)，解压后安装整个 `hongbao-studio` 目录。运行脚本需要 Python 3.10 或更高版本。

```text
请从以下仓库安装岁笺 Skill，先阅读 SKILL.md。
https://github.com/taorobotics/hongbao-studio/tree/main/skills/hongbao-studio
按当前环境安装完整的 hongbao-studio 目录，保留已有的本地修改。
进入安装目录，运行 python -X utf8 scripts/studio.py --list，报告三款模板的名称。
如果安装或验证失败，请说明原因。不要向我索取 API Key。
```

安装成功后，试试下面这句。

```text
请用「青山共月」做一份羊年试样，祝福语写「月圆人亦圆」。
给我能离线打开的网页和能导回编辑器的 JSON 配方。
```

**离线编辑**　套用模板、换图、调整构图和导出不需要 API Key。配方只保存参数，自选原图需另外保管。

**生成新画稿**　可用自己的 API Key 联网调用图像服务。请自行配置密钥，切勿发给 AI 助手或写入配方。

试样不代表已通过微信审核。正式发放前请在[微信红包封面开放平台](https://cover.weixin.qq.com/)核实资格与授权要求。

## 赞助商 · LinoRoute

[API 中转站](https://linoroute.com/)　·　[AI 会员代充](https://shop.linoroute.com/)

会员代充暂不支持在中国大陆购买或使用。制作和导出封面无需购买以上服务。
