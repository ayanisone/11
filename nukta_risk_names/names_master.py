# (devanagari, roman, group, original_sound_of_ज)
# group A: Urdu/Arabic names whose letter is jeem (ج) -> correct sound j
# group B: Urdu/Arabic names whose letter is zay/zaal/zuad (ز ذ ض ظ) -> correct sound z, usually written WITHOUT nukta in Hindi
# group C: native Hindi/Sanskrit names with ज -> j (control + final-ज names)
# group D: names with राज (Raj) at start / middle / end, plus राज़ (secret) contrast
A=[("अजमल","Ajmal"),("अमजद","Amjad"),("जमील","Jameel"),("जमीला","Jameela"),("जमाल","Jamal"),("जमालुद्दीन","Jamaluddin"),
("जावेद","Javed"),("जलाल","Jalal"),("जलील","Jaleel"),("जुनैद","Junaid"),("जाफर","Jafar"),("जव्वाद","Jawwad"),("मजीद","Majeed"),
("माजिद","Majid"),("माजिदा","Majida"),("नजीब","Najeeb"),("नजमा","Najma"),("नजमुद्दीन","Najmuddin"),("जहांगीर","Jahangir"),
("जहांआरा","Jahanara"),("जन्नत","Jannat"),("जब्बार","Jabbar"),("वाजिद","Wajid"),("वाजिदा","Wajida"),("साजिद","Sajid"),
("साजिदा","Sajida"),("खदीजा","Khadija"),("हाजरा","Hajra"),("शुजात","Shujaat"),("मुजीब","Mujeeb"),("मुजाहिद","Mujahid"),
("वजाहत","Wajahat"),("जौहर","Jauhar"),("जमशेद","Jamshed"),("अर्जुमंद","Arjumand"),("हिजाब","Hijab"),("सिराज","Siraj"),
("मेराज","Meraj"),("ताज","Taj"),("ताजुद्दीन","Tajuddin"),("जीलानी","Jilani"),("जुम्मन","Jumman"),("नाजिम","Najim"),
("मजहर","Majhar"),("फजल","Fajal"),("हुजैफा","Huzaifa")]
# NB: मजहर/फजल/हुजैफा are actually z in Urdu (Mazhar, Fazl, Huzaifa); moved to B below
A=[a for a in A if a[0] not in ("मजहर","फजल","हुजैफा")]
B=[("जाकिर","Zakir"),("जाहिद","Zahid"),("जाहिदा","Zahida"),("जुबैर","Zubair"),("जुबैदा","Zubaida"),("जैनब","Zainab"),
("जीनत","Zeenat"),("जरीना","Zareena"),("जीशान","Zeeshan"),("जहीर","Zaheer"),("जाहिरा","Zahira"),("नजीर","Nazir"),
("अजीज","Aziz"),("अजीजा","Aziza"),("इम्तियाज","Imtiaz"),("एजाज","Ejaz"),("रजिया","Raziya"),("फिरोज","Firoz"),
("फिरोजा","Firoza"),("जफर","Zafar"),("जफरुल्लाह","Zafarullah"),("जोया","Zoya"),("जुल्फिकार","Zulfikar"),("नाजिया","Nazia"),
("फैज","Faiz"),("फैयाज","Fayaz"),("रियाज","Riyaz"),("नियाज","Niyaz"),("शहनाज","Shahnaz"),("परवेज","Parvez"),
("मुमताज","Mumtaz"),("नाज","Naaz"),("नाजनीन","Nazneen"),("रिजवान","Rizwan"),("रिजवाना","Rizwana"),("अजहर","Azhar"),
("मजहर","Mazhar"),("इजहार","Izhar"),("जैद","Zaid"),("जारा","Zara"),("जिया","Ziya"),("जियाउल","Ziyaul"),("हाफिज","Hafiz"),
("निजाम","Nizam"),("निजामुद्दीन","Nizamuddin"),("गजाला","Ghazala"),("गुलजार","Gulzar"),("सरफराज","Sarfaraz"),
("शाहबाज","Shahbaz"),("फजल","Fazal"),("हुजैफा","Huzaifa"),("मिर्जा","Mirza"),("अजान","Azaan"),("आजम","Azam"),
("मोअज्जम","Moazzam"),("जुहैर","Zuhair"),("जकिया","Zakiya"),("जेबा","Zeba"),("रजा","Raza"),("मुर्तजा","Murtaza")]
C=[("जय","Jay"),("जया","Jaya"),("अजय","Ajay"),("विजय","Vijay"),("संजय","Sanjay"),("धनंजय","Dhananjay"),("जयेश","Jayesh"),
("जगदीश","Jagdish"),("जितेंद्र","Jitendra"),("जीवन","Jeevan"),("जानकी","Janaki"),("जमुना","Jamuna"),("अर्जुन","Arjun"),
("अंजलि","Anjali"),("रंजना","Ranjana"),("सुजाता","Sujata"),("जयंत","Jayant"),("जनार्दन","Janardan"),("जगजीत","Jagjeet"),
("गिरिजा","Girija"),("पूजा","Pooja"),("जाह्नवी","Jahnavi"),("बृजेश","Brijesh"),("ब्रजमोहन","Brajmohan"),
("सरोज","Saroj"),("मनोज","Manoj"),("नीरज","Neeraj"),("पंकज","Pankaj"),("धीरज","Dheeraj"),("अनुज","Anuj"),("सूरज","Suraj"),
("जलज","Jalaj"),("अंबुज","Ambuj"),("तनुज","Tanuj")]
D=[("राज","Raj","alone"),("राज़","Raaz (secret, nukta)","contrast"),("राजा","Raja","start"),("राजू","Raju","start"),("राजन","Rajan","start"),
("राजेश","Rajesh","start"),("राजीव","Rajeev","start"),("राजेंद्र","Rajendra","start"),("राजिंदर","Rajinder","start"),
("राजकुमार","Rajkumar","start"),("राजकुमारी","Rajkumari","start"),("राजेश्वर","Rajeshwar","start"),("राजेश्वरी","Rajeshwari","start"),
("राजश्री","Rajshree","start"),("राजलक्ष्मी","Rajlakshmi","start"),("राजवीर","Rajveer","start"),("राजपाल","Rajpal","start"),
("राजमोहन","Rajmohan","start"),("राजनाथ","Rajnath","start"),("राजकिशोर","Rajkishore","start"),("राजदीप","Rajdeep","start"),
("राजबीर","Rajbir","start"),("राजरानी","Rajrani","start"),("राजबाला","Rajbala","start"),("राजगोपाल","Rajgopal","start"),
("राजशेखर","Rajshekhar","start"),("राजीवा","Rajeeva","start"),("राजिया","Rajiya","start"),("राजानंदन","Rajanandan","start"),
("राजकृष्णन","Rajkrishnan","start"),
("सुंदरराजन","Sundararajan","middle"),("नागराजन","Nagarajan","middle"),("गोविंदराजन","Govindarajan","middle"),("त्यागराजन","Thyagarajan","middle"),
("पृथ्वीराज","Prithviraj","end"),("युवराज","Yuvraj","end"),("धर्मराज","Dharmaraj","end"),("नटराज","Nataraj","end"),("हंसराज","Hansraj","end"),
("देवराज","Devraj","end"),("शिवराज","Shivraj","end"),("नागराज","Nagraj","end"),("गजराज","Gajraj","end"),("धनराज","Dhanraj","end"),
("बृजराज","Brijraj","end"),("ऋषिराज","Rishiraj","end"),("यशराज","Yashraj","end"),("जसराज","Jasraj","end"),("बलराज","Balraj","end"),
("हेमराज","Hemraj","end"),("सुखराज","Sukhraj","end"),("मानराज","Manraj","end"),("दिलराज","Dilraj","end"),("हरिराज","Hariraj","end")]
# E: other nukta letters (क़ ख़ ग़ फ़) commonly written without nukta - NOT auto-verifiable
E=[("कासिम","Qasim","क़"),("कादिर","Qadir","क़"),("कुरैशी","Qureshi","क़"),("कमर","Qamar","क़"),("फारूक","Farooq","क़ फ़"),("रफीक","Rafiq","क़ फ़"),
("तारिक","Tariq","क़"),("शफीक","Shafiq","क़ फ़"),("इकबाल","Iqbal","क़"),("साकिब","Saqib","क़"),("अकील","Aqeel","क़"),("मुश्ताक","Mushtaq","क़"),
("इश्फाक","Ishfaq","क़ फ़"),("खालिद","Khalid","ख़"),("खान","Khan","ख़"),("खुर्शीद","Khursheed","ख़"),("अख्तर","Akhtar","ख़"),
("बख्तियार","Bakhtiyar","ख़"),("खलील","Khaleel","ख़"),("खुशबू","Khushboo","ख़"),("गुलाम","Ghulam","ग़"),("गफूर","Ghafoor","ग़ फ़"),
("गालिब","Ghalib","ग़"),("गौस","Ghaus","ग़"),("फैसल","Faisal","फ़"),("फरहान","Farhan","फ़"),("फातिमा","Fatima","फ़"),
("फरीदा","Farida","फ़"),("आसिफ","Asif","फ़"),("यूसुफ","Yusuf","फ़"),("आरिफ","Arif","फ़"),("शफकत","Shafqat","फ़ क़")]
