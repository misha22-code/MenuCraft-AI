# import sys
# import os

# # Add project root to PYTHONPATH
# sys.path.append(os.path.dirname(__file__))

# import streamlit.web.cli as stcli

# if __name__ == "__main__":
#     sys.argv = ["streamlit", "run", "app/main.py"]
#     sys.exit(stcli.main())


# run.py

# import sys
# import os

# sys.path.append(os.path.dirname(__file__))

# import streamlit.web.cli as stcli

# if __name__ == "__main__":
#     sys.argv = ["streamlit", "run", "app/main.py"]
#     sys.exit(stcli.main())


import sys
import os

sys.path.append(os.path.dirname(__file__))

import streamlit.web.cli as stcli

if __name__ == "__main__":
    sys.argv = ["streamlit", "run", "app/main.py"]
    sys.exit(stcli.main())
