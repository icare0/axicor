use axicor_core::ipc::{SpikeBatchHeaderV2, RouteUpdate, ExternalIoHeader};
fn check_pod<T: bytemuck::Pod>() {}
fn main() {
    check_pod::<SpikeBatchHeaderV2>();
    check_pod::<RouteUpdate>();
    check_pod::<ExternalIoHeader>();
}
