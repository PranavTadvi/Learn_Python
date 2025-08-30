def freq(myStr):
    st_dict = {}

    for ch in myStr:
        if ch not in st_dict:
            st_dict[ch] = 1
        else:
            st_dict[ch] = st_dict[ch] + 1

    for ch, count in st_dict.items():
        print(f"{ch} occures {count} times")


freq("hellooo")
