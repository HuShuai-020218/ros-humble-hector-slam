#include "rclcpp/rclcpp.hpp"
int main(int argc, char ** argv) {
  rclcpp::init(argc, argv);
  auto node = std::make_shared<rclcpp::Node>("hector_slam_wrapper_node");
  RCLCPP_INFO(node->get_logger(), "hector_slam_wrapper_node started (placeholder).");
  rclcpp::spin(node);
  rclcpp::shutdown();
  return 0;
}
