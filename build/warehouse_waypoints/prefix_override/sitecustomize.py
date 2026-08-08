import sys
if sys.prefix == '/usr':
    sys.real_prefix = sys.prefix
    sys.prefix = sys.exec_prefix = '/root/workspaces/warehouse-waypoint-nav-abdulaziz-jimmeie/install/warehouse_waypoints'
