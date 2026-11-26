AI BOLI – ऐप सेटअप (मुफ्त शुरुआत)

इस ZIP में ऐप का पूरा source code है। यह अभी तैयार source project है; इंटरनेट पर live चलाने के लिए इसे एक बार deploy करना होगा।

आसान तरीका: Render पर deploy
1. GitHub पर मुफ्त account बनाएं।
2. इस ZIP को extract करें और सभी फाइलें GitHub की नई repository में upload करें।
3. Render.com पर मुफ्त account बनाएं और GitHub से sign in करें।
4. New + > Web Service चुनें और ai-boli repository connect करें।
5. Build Command: pip install -r requirements.txt
6. Start Command: gunicorn app:app
7. Free plan चुनकर Deploy करें।
8. Deploy पूरा होने पर Render आपको https://....onrender.com लिंक देगा। उसे मोबाइल Chrome में खोलें।
9. Chrome के menu (⋮) में Add to Home screen / Install app चुनें।

महत्वपूर्ण:
- आवाज़ बनाने के लिए इंटरनेट जरूरी है।
- ऐप Edge TTS के ऑनलाइन voice service का उपयोग करता है; यह मुफ्त उपयोग के लिए उपलब्ध हो सकता है, लेकिन सेवा/सीमाएँ बदल सकती हैं। इसे commercial/महत्वपूर्ण उपयोग से पहले provider की शर्तें जाँचें।
- Render की free service idle रहने पर sleep हो सकती है; पहली request शुरू होने में समय लग सकता है।
- Adam (ElevenLabs की खास आवाज) इस ऐप में नहीं है। हिंदी पुरुष विकल्प Madhur है, जो एक अलग आवाज़ है।
- ऐप में फिलहाल एक बार में 5,000 अक्षरों की सीमा रखी गई है।
